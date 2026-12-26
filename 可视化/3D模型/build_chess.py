"""Regenerate the fan chess set and offline assets with Python, numpy and Pillow."""
from pathlib import Path
import json, base64, struct
import numpy as np
from PIL import Image, ImageDraw

root = Path(__file__).parent / 'assets/chess'
root.mkdir(exist_ok=True)
colors = ['3b354c','e6d9b9','805533','100d1c','603326','e2c598']
palette = np.array([list(bytes.fromhex(c)) for c in colors])
shapes = {}

def grid(p, mat):
    p = np.array(p)
    a,b,c,d = p[:-1,:-1],p[1:,:-1],p[1:,1:],p[:-1,1:]
    faces = np.stack([a,b,c,a,c,d],2).reshape(-1,3,3)
    shapes.setdefault(mat,[]).append(faces)

def box(x,y,z,w,h,l,m):
    for i in range(3):
        for sign in [-1,1]:
            p = np.array([[[sign,u,v*sign] for v in [-1,1]] for u in [-1,1]])
            grid(np.roll(p,i,2)*[w,h,l]/2+[x,y,z],m)

def turn(profile,m,wave=0,n=32):
    grid([[[r*np.cos(t),y+wave*r*np.cos(4*t),r*np.sin(t)]
           for t in np.linspace(0,2*np.pi,n+1)] for y,r in profile],m)

def soften(points):
    p=np.array(points)
    for _ in range(2):
        p=np.vstack([p[0],np.stack([.75*p[:-1]+.25*p[1:],.25*p[:-1]+.75*p[1:]],1).reshape(-1,p.shape[1]),p[-1]])
    return p

def body(profile,m,z=0,depth=.82,x=0):
    grid([[[x+r*np.cos(t),y,z+depth*r*np.sin(t)] for t in np.linspace(0,2*np.pi,33)]
          for y,r in soften(profile)],m)

def strand(points,m,depth=1):
    # Centreline (x, height, z, radius), with a flattened elliptical section.
    p=soften(points)
    rings=[]
    for (x,y,z,r),(dx,dy,_,_) in zip(p,np.gradient(p,axis=0)):
        a=np.arctan2(dy,dx)
        rings.append([[x-r*np.sin(a)*np.cos(t),y+r*np.cos(a)*np.cos(t),z-depth*r*np.sin(t)] for t in np.linspace(0,2*np.pi,17)])
    grid(rings,m)

def panel(rows,m,sign=1,thick=.024):
    """Folded relief with a raised centre crease and a recessed back."""
    rings=[]
    for y,l,r,z,w in rows:
        ring=[]
        for t,h in [(0,0),(.05,.32),(.48,1),(.52,1),(.95,.32),(1,0),(.95,-1),(.5,-1.6),(.05,-1),(0,0)]:
            ring.append([sign*(l+(r-l)*t),y,z+(w-z)*t+thick*h])
        rings.append(ring[::sign])
    # Rows run from top to bottom, front edges from left to right.
    grid(rings,m)

def shadow(m):
    body([(.13,0),(.16,.35),(.25,.39),(.34,.24),(.55,.14),(.76,.17),
          (.98,.285),(1.11,.309),(1.16,.18),(1.23,.12),(1.29,0)],m)
    # The hood and inset share a continuous seam to avoid overlapping surfaces.
    hood=soften([(1.17,0),(1.22,.13),(1.39,.25),(1.51,.21),(1.68,.13),(1.76,.035),(1.76,0)])
    shell,mask=[],[]
    for y,r in hood:
        angle=max(0,min(.94,(1.62-y)*5.4,(y-1.28)*8.5))
        shell.append([[r*np.sin(t),y,.94*r*np.cos(t)] for t in np.linspace(-angle,-2*np.pi+angle,33)])
        mask.append([[r*np.sin(t),y,.94*r*np.cos(t)-.052*(angle**2-t**2)] for t in np.linspace(angle,-angle,17)])
    grid(shell,m)
    grid(mask,m)
    for a in [-1,1]:
        # Upper collar turns from the chin past the sides of the hood.
        panel([(1.615,.362,.362,-.014,-.014),(1.49,.179,.327,.19,.012),
               (1.4,.067,.283,.267,.083),(1.354,0,.253,.28,.108),
               (1.26,0,.201,.237,.118),(1.15,0,.104,.175,.14),(1.09,0,0,.221,.221)],m,a,.031)
        # Broad angular lapels lie over the chest, not around the neck.
        panel([(1.193,.056,.056,.209,.209),(1.128,.05,.143,.261,.244),
               (1.089,.047,.319,.303,.153),(.983,.051,.255,.306,.196),
               (.827,.046,.21,.246,.158),(.692,.062,.174,.195,.129),
               (.58,.106,.163,.153,.101),(.498,.205,.205,.091,.091)],m,a,.038)
    panel([(1.28,0,0,.259,.259),(1.203,-.077,.077,.244,.244),
           (1.107,-.05,.05,.299,.299),(.994,-.037,.037,.31,.31),
           (.846,-.036,.036,.25,.25),(.68,-.047,.047,.192,.192),
           (.515,-.095,.095,.174,.174),(.444,-.069,.069,.194,.194),
           (.396,0,0,.201,.201)],m,thick=.028)
    # Hem curls from behind to the front and tapers at both ends.
    strand([(-.29,.69,-.12,0),(-.43,.53,-.08,.056),(-.41,.35,.15,.104),
            (-.2,.26,.314,.096),(0,.24,.357,.094),(.2,.26,.314,.096),
            (.41,.35,.15,.104),(.43,.53,-.08,.056),(.29,.69,-.12,0)],m)
    strand([(-.21,.36,-.13,0),(.16,.28,-.28,.117),(.41,.43,-.17,.082),(.41,.58,-.09,.05),(.34,.64,-.05,0)],m)

def portrait(m):
    # Cross sections describe jaw, cheekbones, brow and skull independently.
    rows=[(1.053,0,.13,0),(1.077,.061,.092,.067),(1.121,.125,.042,.137),
          (1.194,.167,.016,.179),(1.238,.185,.002,.181),(1.27,.193,0,.179),
          (1.31,.198,0,.19),(1.404,.18,0,.164),(1.491,.103,0,.089),(1.51,0,0,0)]
    grid([[[w*np.cos(t),y,z+d*np.sin(t)] for t in np.linspace(0,2*np.pi,41)]
          for y,w,z,d in soften(rows)],m)
    body([(1.108,0),(1.13,.145),(1.316,.225),(1.448,.195),(1.542,.091),(1.55,0)],m,-.074,.89)
    for a in [-1,1]:
        strand([(a*.137,1.378,.108,0),(a*.186,1.318,.093,.047),(a*.18,1.175,.105,.039),
                (a*.165,1.097,.104,.024),(a*.225,1.064,.064,0)],m,.67)
        panel([(1.528,.015,.015,.004,.004),(1.47,0,.126,.149,.095),
               (1.381,.038,.187,.204,.101),(1.338,.09,.193,.185,.082),
               (1.279,.174,.174,.121,.121)],m,a,.022)
    strand([(0,1.524,.012,0),(.003,1.47,.149,.054),(.012,1.385,.191,.056),(-.018,1.293,.2,0)],m)


def pawn(m):
    # Both sides have the same ball finial and short cylindrical foot.
    turn([(.755+.137*np.sin(t),.137*np.cos(t)) for t in np.linspace(-np.pi/2,np.pi/2,21)],m)
    if m==0:
        body([(.126,0),(.141,.172),(.184,.207),(.217,.226),(.256,.215),
              (.34,.175),(.461,.12),(.489,.114),(.49,0)],m,depth=1)
        body([(.45,0),(.458,.121),(.48,.126),(.578,.115),(.627,.091),(.65,0)],m,depth=1)
    else:
        body([(.135,0),(.149,.163),(.212,.213),(.246,.218),(.394,.155),
              (.515,.122),(.583,.101),(.66,0)],m,depth=1)
        # The mantle flares at the hem and dips towards the centre brooch.
        grid([[[r*np.cos(t),y-drop*np.sin(t)**6,r*np.sin(t)] for t in np.linspace(0,2*np.pi,49)]
              for y,r,drop in [(.5,0,0),(.517,.168,.033),(.528,.173,.033),(.568,.157,.018),
                               (.626,.119,0),(.643,.084,0),(.646,0,0)]],m)
        for width,height,z,mat in [(.055,.083,.17,m),(.043,.067,.183,m)]:
            panel([(.509+height,0,0,z-.015,z-.015),(.509,-width,width,z,z),
                   (.509-height,0,0,z-.012,z-.012)],mat,thick=.019)

def delta_hair(m):
    for a in [-1,1]:
        panel([(1.689,.173,.173,-.046,-.046),(1.598,.119,.209,.016,-.038),
               (1.437,.073,.215,.059,.007),(1.34,.158,.158,0,0)],m,a,.052)
        panel([(1.64,.171,.171,-.005,-.005),(1.487,.119,.195,.078,.046),
               (1.449,.16,.16,.088,.088)],m if m==1 else 3,a,.009)
        strand([(a*.07,1.51,-.09,0),(a*.156,1.36,-.15,.112),(a*.194,1.041,-.183,.1),
                (a*.243,.756,-.139,.075),(a*.303,.682,-.106,0)],m)
    strand([(0,1.48,-.084,0),(0,1.3,-.183,.153),(.021,.906,-.23,.189),
            (.028,.564,-.213,.154),(.197,.29,-.145,.072),(.299,.423,-.08,0)],m,.79)

def alpha_hair(m):
    for a in [-1,1]:
        panel([(1.329,.307,.307,-.074,-.074),(1.267,.161,.251,.04,-.014),
               (1.174,.155,.155,.021,.021)],m,a,.021)
    strand([(0,1.22,0,0),(-.068,1.441,-.064,.148),(-.069,1.306,-.178,.211),
            (.217,.925,-.229,.153),(.298,.568,-.181,.128),
            (.12,.259,-.243,.121),(-.29,.204,-.163,.089),(-.408,.403,-.08,.046),(-.284,.582,-.06,0)],m)
    strand([(-.094,1.468,-.136,0),(.058,1.338,-.293,.072),(.184,1.064,-.312,.052),
            (.441,.826,-.17,.036),(.407,.432,-.132,.046),(.159,.173,-.129,.058),
            (-.232,.186,-.11,.063),(-.321,.357,-.095,.045),(-.255,.472,-.114,0)],m)

def figure(k,m):
    body([(.12,0),(.16,.248),(.26,.246),(.39,.188),(.51,.145),(.66,.161),
          (.819,.222),(.941,.254),(1.021,.218),(1.049,.093),(1.135,.08),(1.154,0)],m,depth=.72)
    portrait(m)
    for a in [-1,1]:
        strand([(a*.131,1.016,0,0),(a*.253,.96,.014,.084),(a*.237,.796,.048,.069),
                (a*.175,.626,.11,.061),(a*.072,.469,.132,.039),(a*.096,.427,.134,0)],m)
        panel([(1.042,.129,.129,.029,.029),(.989,.051,.224,.155,.076),
               (.913,0,.158,.213,.159),(.845,0,.082,.202,.188),(.78,0,0,.194,.194)],m,a)
        panel([(.83,.196,.196,.1,.1),(.728,.069,.173,.156,.103),
               (.515,.032,.125,.144,.093),(.352,.178,.178,.096,.096)],m,a,.016)
        if k not in (1,2):
            strand([(0,1.45,-.035,0),(a*.14,1.39,-.065,.116),(a*.21,1.1,-.134,.095),
                    (a*.18,.84,-.197,.11),(a*.34,.58,-.15,.08),(a*.37,.77,-.1,0)],m)
            strand([(a*.105,1.38,.05,0),(a*.19,1.24,.052,.061),(a*.17,1.086,.095,.041),(a*.29,1.01,.092,0)],m)
    if k==1:
        delta_hair(m)
    if k==2:
        alpha_hair(m)
    if k==3:
        for a in [-1,1]:
            strand([(a*.097,1.39,-.04,0),(a*.34,1.22,-.12,.106),(a*.35,.81,-.07,.066),(a*.27,.39,.14,0)],m)
    if k==4:
        for a in [-1,1]:
            body([(.786,0),(.826,.129),(.931,.132),(.976,0)],m,.107,.78,.112*a)
            strand([(a*.15,.96,.11,0),(a*.07,.68,.15,.06),(a*.19,.45,.14,.047),(a*.29,.54,.12,0)],m)

meshes={}
def finish(key):
    meshes[key]={m:np.concatenate(f) for m,f in shapes.items()}
    shapes.clear()

# Stepped walnut rim with fine brass inlay
for side in (-1,1):
    for offset,width,material in [(4.09,.18,4),(4.13,.022,2),(4.025,.012,2)]:
        box(side*offset,-.013,0,width,.026 if material==4 else .027,8.36,material)
        box(0,-.013,side*offset,8,.026 if material==4 else .027,width,material)
box(0,-.19,0,8.52,.24,8.52,0)
box(0,-.075,0,8.43,.04,8.43,2)
box(0,-.04,0,8.35,.07,8.35,4)
for i in range(8):
    for j in range(8):
        box(i-3.5,-.01,3.5-j,1,.02,1,4+(i+j)%2)
finish('board')
names=[['史莱姆装黑兵','德尔塔','阿尔法','双发束','卷发','暗影'],
       ['披肩白兵','兽耳','长发','双发束','露面白棋','暗影']]
for m,side in enumerate(['dark','light']):
    for k in range(6):
        r=.164 if not k else .259
        turn([(0,0),(0,r),(.105,r),(.115,r*.9),(.14,r),(.159,r),(.16,0)],m,n=16)
        if not k:
            pawn(m)
        elif k==5:
            shadow(m)
        else:
            figure(k,m)
        if k==2:
            # Match the direction of the sweep seen from behind.
            for group in shapes.values():
                for j,tri in enumerate(group):
                    group[j]=tri[:,::-1,:]*[-1,1,1]
        finish(side+str(k))

parts=[dict(id='board',name='棋盘',mesh='board',x=0,z=0)]
for row in [0,1,6,7]:
    for i,k in enumerate([1,2,3,4,5,3,2,1] if row in (0,7) else [0]*8):
        square='ABCDEFGH'[i]+str(row+1)
        parts.append(dict(id=square,name=square+' · '+('浅色' if row<2 else '深色')+names[1 if row<2 else 0][k],mesh=('light' if row<2 else 'dark')+str(k),x=i-3.5,z=3.5-row))

import mesh_io
def export(key,nodes):
    materials=[]
    for i,rgb in enumerate(palette):
        materials.append(dict(pbrMetallicRoughness=dict(baseColorFactor=list((rgb/255)**2.2)+[1],roughnessFactor=.39 if i==0 else .72,metallicFactor=0),
            extensions={'KHR_materials_specular':{'specularFactor':.32 if i==0 else .24}}))
    # Match the actual sword shader, including its muted highlights.
    sword=(root.parent/'shadow_sword/web.glb').read_bytes()
    size=struct.unpack_from('<I',sword,12)[0]
    materials[0]=json.loads(sword[20:20+size])['materials'][0]
    # Preserve the sword finish with a deeper violet-black base.
    base=materials[0]['pbrMetallicRoughness']['baseColorFactor']
    base[:3]=[channel*.43 for channel in base[:3]]
    mesh_io.export(key,nodes,root,meshes,materials)

export('set',parts)
for key in meshes:
    export(key,[dict(mesh=key,name=key,x=0,z=0)])
(root/'parts.js').write_text('const chessParts = '+json.dumps(parts,ensure_ascii=False,indent=2)+';\n',encoding='utf8')

# Orthographic catalogue illustration
im=Image.new('RGB',(1600,1200),'#322832')
draw=ImageDraw.Draw(im)
camera=np.array([[.894,0,-.447],[.29,-.76,.58],[.34,.65,.68]])
for node in sorted(parts,key=lambda p:-10 if p['id']=='board' else p['x']*.34+p['z']*.68):
    triangles=[]
    for m,f in meshes[node['mesh']].items():
        p=(f*([-1,1,-1] if node['z']>0 else [1,1,1])+[node['x'],0,node['z']])@camera.T
        n=np.cross(p[:,1]-p[:,0],p[:,2]-p[:,0])
        ok=n[:,2]>1e-9
        n=n[ok]/np.linalg.norm(n[ok],axis=1)[:,None]
        rgb=palette[m]*(.67+.5*np.maximum(0,n@[-.5,-.7,.5]))[:,None]+55*np.maximum(0,n@[-.28,-.4,.872])[:,None]**28
        for tri,layer,col in zip(p[ok],f[ok,:,1].mean(1)-np.ptp(f[ok,:,1],axis=1)*2,rgb.clip(0,255).astype(int)):
            triangles.append(((layer if node["id"]=="board" else tri[:,2].mean()),(tri[:,:2]*130+[800,650]).flatten().tolist(),tuple(col.tolist())))
    for _,pts,color in sorted(triangles):
        draw.polygon(pts,color)
im.resize((800,600),Image.Resampling.LANCZOS).save(root/'preview.webp',quality=92)

# Shared thumbnails for identical pieces on different squares.
for key,groups in meshes.items():
    if key=='board': continue
    im=Image.new('RGB',(640,480),'#aaa3ba' if key.startswith('dark') else '#504958')
    draw=ImageDraw.Draw(im)
    angle=np.deg2rad(195 if key in ('dark1','dark2') else 24)
    c,s=np.cos(angle),np.sin(angle)
    rot=np.array([[c,0,s],[0,1,0],[-s,0,c]])
    points=np.concatenate(list(groups.values()))@rot
    lo=points.min((0,1))
    hi=points.max((0,1))
    scale=408/(hi[1]-lo[1])
    triangles=[]
    for m,f in groups.items():
        v=(f@rot-(lo+hi)/2)*scale
        n=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0])
        ok=n[:,2]>0
        n=n[ok]/np.linalg.norm(n[ok],axis=1)[:,None]
        rgb=palette[m]*(.59+.62*np.maximum(0,n@[-.5,.65,.55]))[:,None]
        for tri,col in zip(v[ok],rgb.clip(0,255).astype(int)):
            triangles.append((tri[:,2].mean(),(tri[:,:2]*[1,-1]+[320,240]).flatten().tolist(),tuple(col.tolist())))
    for _,pts,color in sorted(triangles):
        draw.polygon(pts,color)
    im.resize((400,300),Image.Resampling.LANCZOS).save(root/(key+'.webp'),quality=92)
