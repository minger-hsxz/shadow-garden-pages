"""Procedural props. Dial paths traced in the 600 px reference coordinate system."""
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from mesh_io import export

shapes={}
def grid(p,m):
    p=np.array(p)
    a,b,c,d=p[:-1,:-1],p[1:,:-1],p[1:,1:],p[:-1,1:]
    shapes.setdefault(m,[]).append(np.stack([a,b,c,a,c,d],2).reshape(-1,3,3))

def tube(path,r,m,z=0,n=12):
    p=np.array(path,float)
    t=np.gradient(p,axis=0)
    t/=np.linalg.norm(t,axis=1)[:,None]
    a=np.linspace(0,2*np.pi,n+1)[:,None]
    cross=np.c_[t[:,1],-t[:,0]]
    grid([np.c_[q+w*np.cos(a)*v,z+h*np.sin(a)] for q,v,(w,h) in zip(p,cross,np.broadcast_to(r,p.shape))],m)

def oval(x,y,w,h):
    a=np.linspace(0,2*np.pi,65)
    return np.c_[x+w*np.cos(a),y+h*np.sin(a)]

def bead(x,y,z,w,h,d,m,n=24):
    a=np.linspace(0,2*np.pi,n+1)
    grid([np.stack([x+w*np.cos(a)*np.cos(b),y+h*np.sin(a)*np.cos(b),np.full_like(a,z+d*np.sin(b))],1)
          for b in np.linspace(np.pi/2,-np.pi/2,17)],m)

def disk(r,z,m):
    grid([np.c_[oval(305,326,w,w),np.full(65,z)] for w in [0,r]],m)

# Each moving mesh uses a local pivot. Both clips share the hand tracks.
parts={}
def collect(name,pivot):
    parts[name]=(pivot,shapes.copy())
    shapes.clear()

def hinge(angle):
    a=np.deg2rad(angle)/2
    return [np.sin(a),0,0,np.cos(a)]

def clock_animation(g,data):
    def add(values,kind):
        a=np.asarray(values,dtype='<f4').reshape(len(values),-1)
        i=len(g['accessors'])
        g['bufferViews'].append(dict(buffer=0,byteOffset=len(data),byteLength=a.nbytes))
        data.extend(a.tobytes())
        g['accessors'].append(dict(bufferView=i,componentType=5126,count=len(a),type=kind,
                                   min=a.min(0).tolist(),max=a.max(0).tolist()))
        return i
    tracks=[]
    # Compress the seconds track separately to keep the fast rewind legible.
    duration=30 if active else 120
    for turns in [1,12,48]:
        t=np.linspace(0,duration,4*turns+1)
        a=t*np.pi*turns/duration*(1 if active else -1)
        tracks.append(dict(input=add(t,'SCALAR'),output=add(np.c_[t*0,t*0,np.sin(a),np.cos(a)],'VEC4')))
    g['animations']=[]
    for name,angle in [('Open',115),('Closed',0)]:
        lid=dict(input=add([0,duration],'SCALAR'),output=add([hinge(angle)]*2,'VEC4'))
        channels=[dict(sampler=i,target=dict(node=i+1,path='rotation')) for i in range(4)]
        g['animations'].append(dict(name=name,samplers=tracks+[lid],channels=channels))

def export_watch(key,root,mats,center):
    nodes=[]
    meshes={}
    for name,(pivot,groups) in parts.items():
        offset=(np.array(pivot)-[*center,0])*[.003,-.003,.003]
        node=dict(mesh=name,name=name,x=0,z=0,pivot=offset.tolist())
        if name=='Lid':
            node['rotation']=hinge(115)
        else:
            for m,f in groups.items():
                shapes.setdefault(m,[]).extend(f)
        nodes.append(node)
        meshes[name]={m:(np.concatenate(f)[:,::-1]-pivot)*[.003,-.003,.003] for m,f in groups.items()}
    export(key,nodes,root,meshes,mats,clock_animation)
    parts.clear()

def save(folder,key,colors,scale,center,angle=0):
    root=Path(__file__).parent/'assets'/folder
    root.mkdir(exist_ok=True)
    rgb=np.array([list(bytes.fromhex(c)) for c in colors])
    mats=[]
    for i,c in enumerate(rgb):
        metal=i in (0,1)
        mat=dict(name='finish'+str(i),doubleSided=True,pbrMetallicRoughness=dict(
            baseColorFactor=list((c/255)**2.2)+[1],roughnessFactor=.29 if metal else .42,metallicFactor=.62 if metal else .08))
        if key=='active' and i>=5:
            mat['emissiveFactor']=list((c/255)**2.2*.48)
        if folder=="crowbar_01" and key=="steel":
            mat.update(name="Steel")
            mat["pbrMetallicRoughness"].update(metallicFactor=.96,roughnessFactor=.34)
        mats.append(mat)
    if parts:
        export_watch(key,root,mats,center)
    mesh={m:(np.concatenate(f)-[*center,0])*[.003,-.003,-.003] for m,f in shapes.items()}
    # Reference depth increases toward camera. Flip Y and reverse winding.
    mesh={m:f[:,::-1]*[1,1,-1] for m,f in mesh.items()}
    if folder!="watch":
        export(key,[dict(mesh=key,name=folder,x=0,z=0)],root,{key:mesh},mats)
    im=Image.new('RGB',(1200,900),'#252335')
    draw=ImageDraw.Draw(im)
    for i in range(720,0,-4):
        k=1-i/720
        if folder=="crowbar_01": k=.85+.55*k
        draw.ellipse((600-i,450-i,600+i,450+i),fill=(37+int(k*65),35+int(k*57),53+int(k*67)))
    tris=[]
    c,s=np.cos(angle),np.sin(angle)
    for m,f in mesh.items():
        if folder=="crowbar_01":
            f=f@np.array([[1,0,0],[0,.8,-.6],[0,.6,.8]])
        p=f@np.array([[c,s,0],[-s,c,0],[0,0,1]])
        normal=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
        ok=normal[:,2]>1e-12
        normal=normal[ok]/np.linalg.norm(normal[ok],axis=1)[:,None]
        tone=.62+.53*np.maximum(0,normal@[-.5,.62,.6])
        col=rgb[m]*tone[:,None]+130*np.maximum(0,normal@[-.34,.36,.866])[:,None]**30
        for t,color in zip(p[ok],col.clip(0,255).astype(int)):
            tris.append((t[:,2].mean(),(t[:,:2]*[scale,-scale]+[600,450]).flatten().tolist(),tuple(color.tolist())))
    for _,pts,color in sorted(tris):
        draw.polygon(pts,color)
    im.resize((800,600),Image.Resampling.LANCZOS).save(root/('preview.webp' if key=='web' else key+'.webp'),quality=94)
    shapes.clear()

# Quarter-circle elbow with a flared, bifurcated claw.
arc=np.linspace(0,np.pi/2,17)
bend=[(20-20*np.cos(a),62-20*np.sin(a)) for a in arc]
tube([(0,532),(0,531),(0,501),(0,82),*bend,(42,42),(59,42),(63,42)],
     [(0,0),(3,13),(10,10),(10,10)]+[(10,10)]*len(bend)+[(9,11),(7,14),(6,14)],0,n=32)
for side in (-1,1):
    tube([(54,42+side*6),(62,42+side*7),(77,42+side*8),(107,42+side*10),(109,42+side*10)],
         [(5,4),(7.2,5.8),(6.6,5),(5,2),(0,0)],0,n=24)
    # Rotate both teeth around the short arm so the slot spans the Z axis.
    tooth=shapes[0][-1]
    tooth[:]= (tooth-[0,42,0]) @ [[1,0,0],[0,0,1],[0,-1,0]] + [0,42,0]
original=shapes.copy()
save('crowbar_01','steel',['b1bac4'],895,(36,274),-.94)
shapes.update(original)
save('crowbar_01','web',['383649'],895,(36,274),-.94)

for active in (False,True):
    bead(305,326,0,265,265,30,0,96)
    for r,z,w,m in [(254,12,10,1),(246,22,8,0),(239,29,4,1),(182,34,2,0),(123,37,2,5),(231,-15,4,1),(182,-22,3,0)]:
        tube(oval(305,326,r,r),w,m,z)
    for r,z,m in [(240,32,2),(181,35,3),(122,47,4)]:
        disk(r,z,m)
    # Domed center
    bead(305,326,41,120,120,9,4,64)
    def line(points,w=6,m=5,z=39):
        tube(points,w,m,z)
        for x,y in (points[0],points[-1]):
            bead(x,y,z,w,w,w,m,12)
    for path in [
        [(365,195),(404,195)],[(422,241),(458,241),(451,268),(444,277),(422,277)],
        [(498,312),(532,312)],[(509,314),(509,340),(516,348),(534,348)],
        [(495,419),(503,400)],[(472,440),(506,440)],[(484,441),(484,456)],
        [(389,527),(419,527)],[(287,514),(294,532)],[(290,555),(325,555)],[(312,553),(321,534)],
        [(211,490),(201,493),(185,521),(211,521)],[(119,431),(119,450)],
        [(82,307),(82,340),(90,349),(112,349)],[(108,307),(108,329)],
        [(204,203),(239,203)],[(218,188),(253,188)]]:
        line(path)
    for x,y,w,h in [(172,255,16,18),(119,419,19,12),(405,501,15,10)]:
        tube(oval(x,y,w,h),6,5,40)
    for x,y in [(101,275),(136,201),(475,201),(510,275)]:
        a=np.arange(11)*np.pi/5
        r=np.where(np.arange(11)%2,8,18)
        # Solid faceted five-point stars with a gilt rim
        for k,z,m in [(1.15,34,0),(1,37,6)]:
            grid([np.c_[x+r*np.sin(a)*k*t,y-r*np.cos(a)*k*t,np.full(11,h)]
                  for t,h in [(1,z-3),(1,z),(0,z+10)]],m)
    for x,y in [(169,397),(233,459),(377,459),(441,397)]:
        tube([(x,y-11),(x,y),(x,y+11)],[(0,0),(7,5),(0,0)],7,41,n=4)
    for a in np.arange(4)*np.pi/2:
        def radial(points):
            return np.array(points)@[[np.cos(a),np.sin(a)],[-np.sin(a),np.cos(a)]]+[305,326]
        for side in [-1,1]:
            line(radial([(180,0),(169,side*11),(169,side*16)]),3,0,42)
        tube(radial([(180,0),(158,0),(134,0)]),[(1,1),(8,7),(0,0)],0,42)
    # Bail, winding crown and paired foliage
    tube(oval(305,-9,110,57),8,0)
    tube([(305,-67),(305,-15),(305,65)],[(0,0),(18,18),(13,13)],0)
    for y in range(-30,-5,6):
        bead(305,y,0,27,4,24,1)
    for side in [-1,1]:
        def mirror(points):
            return [(305+side*x,y) for x,y in points]
        line(mirror([(0,22),(67,35),(129,87),(201,167)]),12,1,36)
        for j in range(5):
            x=42+j*29
            y=38+j*24
            tube(mirror([(x,y),(x+17,y+4),(x+46,y+35)]),[(0,0),(12,8),(0,0)],0,48)
            line(mirror([(x+40,y+37),(x+12,y+36),(x-5,y+29),(x-2,y+20)]),4,0,49)
        for j in range(3):
            line(mirror([(9+j*12,86),(8+j*10,129-j*9),(17+j*10,150-j*10),(29+j*10,157-j*10)]),6,0,52)
    for a in np.arange(8)*np.pi/4:
        bead(305+31*np.cos(a),67+31*np.sin(a),58,17,20,12,0)
    bead(305,67,68,24,24,14,1)
    bead(305,67,76,18,18,16,6)
    bead(305,160,50,15,21,10,0)
    bead(305,326,75,26,26,15,0)
    bead(305,326,87,13,13,6,1)
    bead(305,326,92,9,9,4,0)
    bead(305,326,-30,43,43,5,1)
    # Beaded bezel and chased veins in the gold leaves
    for a in np.arange(96)*np.pi/48:
        bead(305+246*np.cos(a),326+246*np.sin(a),29,3,3,3,0,8)
    for side in [-1,1]:
        for j in range(5):
            x=42+j*29
            y=38+j*24
            line(mirror([(x+6,y+1),(x+20,y+8),(x+37,y+25)]),1.6,1,55)
    for x in [269,341]:
        tube([(x,574),(x,589),(x,590)],[(14,11),(14,11),(0,0)],0,40)
        bead(x,584,70,12,12,44,0)
    tube([(250,584),(360,584)],10,1,104)
    for x in [253,268,342,357]:
        bead(x,584,104,5,12,12,0)
    # The raised case wall meets the lid just below its rolled edge.
    wall=[(249,4),(258,0),(262,9),(262,91),(259,103),(253,105),(249,101),(249,4)]
    grid([np.c_[oval(305,326,r,r),np.full(65,z)] for r,z in wall[::-1]],0)
    for z,w,m in [(28,3,1),(38,3,0),(85,3,1),(96,4,0)]:
        tube(oval(305,326,262,262),w,m,z)
    collect('Case',(305,326,0))
    for name,pts,widths,z,m in [
        ('Hour',[(220,236),(271,292),(305,326)],[(0,0),(21,6),(9,4)],57,0),
        ('Minute',[(305,326),(341,414),(351,438)],[(8,4),(5,3),(0,0)],68,0),
        ('Second',[(305,326),(297,204)],[(2,2),(2,2)],77,1)]:
        tube(pts,widths,m,z,n=8)
        if name=='Second':
            bead(297,204,77,5,5,4,0)
        collect(name,(305,326,0))
    # Domed lid with a recessed inner surface and a rounded lip.
    radii=np.linspace(0,254,49)
    profile=[(r,116) for r in radii]+[(257,115),(258,111),(257,107)]
    profile.extend((r,106) for r in radii[::-1])
    angles=np.linspace(0,2*np.pi,129)
    grid([np.c_[305+r*np.cos(angles),326+r*np.sin(angles),np.full_like(angles,z)]
          for r,z in profile],0)
    for r,z,w,m in [(254,112,6,1),(246,116,4,0),(226,116,2,1),(210,116,2,1),
                    (65,116,4,1),(240,106,3,0),(217,106,2,1),(50,106,2,1)]:
        tube(oval(305,326,r,r),w,m,z)
    for a in np.arange(24)*np.pi/12:
        v=np.array([np.sin(a),np.cos(a)])
        for start,peak,end,width,z in [(69,97,197,7,116),(50,84,210,3,106)]:
            r=np.linspace(start,end,25)
            w=np.interp(r,[start,peak,end],[0,width,0])
            tube([305,326]+r[:,None]*v,np.c_[w,w*.55],1,z)
    bead(305,326,116,43,43,7,1)
    bead(305,326,121,28,28,8,6)
    # Bend both faces and all relief together, leaving the hinge axis fixed.
    for group in shapes.values():
        for f in group:
            radius2=((f[...,:2]-[305,326])**2).sum(axis=-1)
            f[...,2]+=72*(1-radius2/258**2)
    tube([(282,584),(328,584)],13,0,104)
    collect('Lid',(305,584,104))
    save('watch','active' if active else 'web',
         ['e7b969','8e5637','fff1dc']+(['89b1f0','51356f','ed3151','ff145c','ffe2ff'] if active else
         ['abc9df','425f91','906533','60a76b','f5faff']),415,(305,263))

