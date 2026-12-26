import json, base64, struct
import numpy as np

def export(key,nodes,root,meshes,materials,animate=None):
    data=bytearray()
    g=dict(asset={'version':'2.0'},scene=0,scenes=[dict(nodes=list(range(len(nodes))))],nodes=[],meshes=[],materials=[],accessors=[],bufferViews=[])
    g['extensionsUsed']=['KHR_materials_specular']
    g["materials"]=materials
    ids={}
    def attribute(a):
        a=a.reshape(-1,3).astype('<f4')
        i=len(g['accessors'])
        g['bufferViews'].append(dict(buffer=0,byteOffset=len(data),byteLength=a.nbytes))
        data.extend(a.tobytes())
        g['accessors'].append(dict(bufferView=i,componentType=5126,count=len(a),type='VEC3',min=a.min(0).tolist(),max=a.max(0).tolist()))
        return i
    for node in nodes:
        mesh=node['mesh']
        if mesh not in ids:
            ids[mesh]=len(ids)
            primitives=[]
            for m,f in meshes[mesh].items():
                normals=np.cross(f[:,1]-f[:,0],f[:,2]-f[:,0])
                size=np.linalg.norm(normals,axis=1)
                ok=size>1e-9
                vertices=f[ok].reshape(-1,3)
                if mesh=='board':
                    normals=np.repeat(normals[ok]/size[ok,None],3,axis=0)
                    attributes=dict(POSITION=attribute(vertices),NORMAL=attribute(normals))
                    primitives.append(dict(material=m,attributes=attributes))
                    continue
                unique,indices=np.unique(vertices.round(6),axis=0,return_inverse=True)
                indices=indices.ravel()
                smooth=np.zeros_like(unique)
                np.add.at(smooth,indices,np.repeat(normals[ok],3,axis=0))
                smooth/=np.maximum(np.linalg.norm(smooth,axis=1)[:,None],1e-12)
                attributes=dict(POSITION=attribute(unique),NORMAL=attribute(smooth))
                idx=indices.astype('<u4')
                i=len(g['accessors'])
                g['bufferViews'].append(dict(buffer=0,byteOffset=len(data),byteLength=idx.nbytes))
                data.extend(idx.tobytes())
                g['accessors'].append(dict(bufferView=i,componentType=5125,count=len(idx),type='SCALAR'))
                primitives.append(dict(material=m,attributes=attributes,indices=i))
            g['meshes'].append(dict(primitives=primitives))
        g['nodes'].append(dict(mesh=ids[mesh],name=node['name'],translation=[node['x'],0,node['z']],rotation=[0,1,0,0] if node['z']>0 else [0,0,0,1]))
        if 'pivot' in node:
            g['nodes'][-1].update(translation=node['pivot'],rotation=node.get('rotation',[0,0,0,1]))
    if animate:
        animate(g,data)
    g['buffers']=[dict(byteLength=len(data))]
    j=json.dumps(g,ensure_ascii=False).encode()
    j+=b' '*(-len(j)%4)
    blob=struct.pack('<4sIII4s',b'glTF',2,28+len(j)+len(data),len(j),b'JSON')+j+struct.pack('<I4s',len(data),b'BIN\0')+data
    (root/(key+'.glb')).write_bytes(blob)
    (root/(key+'.js')).write_text('window.localGLB="'+base64.b64encode(blob).decode()+'";',encoding='ascii')

