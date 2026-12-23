"""Regenerate the robe corner with NumPy and Pillow, then run pack_local.py."""
from pathlib import Path
import json, struct
import numpy as np
from PIL import Image, ImageDraw
out = Path(__file__).parent
u,v = np.meshgrid(np.linspace(0,1,81),np.linspace(0,1,81))
wave = 14*u + 1.4*v + .6*np.sin(v*4)
x = (u-.5)*(.58+1.28*v) + .53*v**2-.32
y = 1-1.64*v-.36*v**4*(1-abs(u-.68)*2)+.055*np.sin(wave+1)*v+.09*u
z = (.065+.105*v)*np.sin(wave)+.34*v**3+.13*np.cos(6*u)
p = np.stack([x,y,z],axis=-1)
dv,du = np.gradient(p,axis=(0,1))
n = np.cross(dv,du)
n /= np.linalg.norm(n,axis=-1,keepdims=True)
# Orient the cloth toward the gallery's default camera.
a = np.radians(55)
rot = np.array([[np.cos(a),0,-np.sin(a)],[0,1,0],[np.sin(a),0,np.cos(a)]])
data = bytearray()
views,access,prims,mats = [],[],[],[]
def put(arr,typ,code):
    arr = np.ascontiguousarray(arr)
    views.append(dict(buffer=0,byteOffset=len(data),byteLength=arr.nbytes))
    data.extend(arr.tobytes())
    access.append(dict(bufferView=len(views)-1,componentType=code,count=len(arr),type=typ,
                       min=np.atleast_1d(arr.min(0)).tolist(),max=np.atleast_1d(arr.max(0)).tolist()))
    return len(access)-1
for arr in (p,n):
    put((arr.reshape(-1,3)@rot).astype('<f4'),'VEC3',5126)
# Soft violet shading across the folds, including under diffuse lighting.
band = np.clip(n @ [-.65,.22,.72],0,1)**5
tint = .065 + .935*band
put(np.repeat(tint.reshape(-1,1),3,axis=1).astype('<f4'),'VEC3',5126)
faces = [[],[],[]]
drawlist = []
for j in range(80):
    for i in range(80):
        edge = min(i,79-i,79-j)
        k = 1 if edge in (2,3,6) else 2 if edge==0 else 0
        b = j*81+i
        faces[k].extend([b,b+81,b+1,b+1,b+81,b+82])
        drawlist.append((z[j,i],j,i,k))
for k,(name,color) in enumerate([('Midnight',[.106,.091,.186]),('Gold',[.20,.137,.052]),('Violet',[.086,.08,.175])]):
    mats.append(dict(name=name,doubleSided=True,extensions={"KHR_materials_specular":{"specularFactor":.12}},pbrMetallicRoughness=dict(baseColorFactor=color+[1],metallicFactor=0,roughnessFactor=.92)))
    prims.append(dict(attributes=dict(POSITION=0,NORMAL=1,COLOR_0=2),indices=put(np.array(faces[k],'<u2'),'SCALAR',5123),material=k))
doc=dict(extensionsUsed=["KHR_materials_specular"],asset=dict(version='2.0'),scene=0,scenes=[dict(nodes=[0])],nodes=[dict(mesh=0)],meshes=[dict(primitives=prims)],materials=mats,buffers=[dict(byteLength=len(data))],bufferViews=views,accessors=access)
s=json.dumps(doc).encode()
s+=b' '*(-len(s)%4)
assert len(data)%4==0 and np.isfinite(n).all()
(out/'web.glb').write_bytes(struct.pack('<4s4I',b'glTF',2,28+len(s)+len(data),len(s),0x4e4f534a)+s+struct.pack('<I4s',len(data),b'BIN\0')+data)
Y,X=np.ogrid[-1:1:1200j,-1.6:1.6:1920j]
bg=np.maximum(0,1-.55*(X**2+Y**2))
im=Image.fromarray(([81,75,103]+bg[:,:,None]*[109,106,109]).astype('uint8'))
d=ImageDraw.Draw(im)
xy=np.stack([960+485*x,625-485*y],axis=-1).reshape(-1,2).tolist()
for _,j,i,k in sorted(drawlist):
    b=j*81+i
    light=band[j,i]
    c=np.array([[18,16,30],[46,36,21],[22,21,39]][k])+light**.78*np.array([[79,74,98],[76,64,42],[66,69,89]][k])
    d.polygon([tuple(xy[t]) for t in (b,b+81,b+82,b+1)],tuple(c.clip(0,255).astype(int)))
im.resize((800,500),Image.Resampling.LANCZOS).save(out/'preview.webp',quality=94)
