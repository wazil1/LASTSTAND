"""Blender 4 en mode arrière-plan, sans import vers Roblox."""
from pathlib import Path
import bpy, json, numpy as np
root=Path(__file__).resolve().parents[3]
out=root/'tmp/fusion90'
out.mkdir(parents=True,exist_ok=True)
for path in sorted((root/'armes-speciales/roblox/import').glob('*/manifeste.json')):
    d=json.loads(path.read_text('utf8'))
    bpy.ops.wm.read_factory_settings(use_empty=True)
    bpy.ops.import_scene.fbx(filepath=str(path.parent/d['fbx']['fichier']))
    for name,p in d['pieces'].items():
        obj=bpy.data.objects[name]
        mesh=obj.data
        mesh.calc_loop_triangles()
        verts=np.array([tuple(obj.matrix_world @ v.co) for v in mesh.vertices])[:,[0,2,1]]*[1,1,-1]
        assert np.max(abs(verts.max(0)-verts.min(0)-p['taille']))<.002,(name,p['taille'],verts.max(0)-verts.min(0))
        assert np.max(abs((verts.max(0)+verts.min(0))/2-p['centre']))<.002,name
        p['v']=np.rint((verts-p['centre'])*10000).astype(int).flatten().tolist()
        tris=list(mesh.loop_triangles)
        faces=np.array([tuple(f.vertices) for f in tris])+1
        if p['type'] in ('texture','alpha'):
            file=d['atlas'][p['atlas']]['images']['couleur']['fichier']
            img=bpy.data.images.load(str(path.parents[1]/'images'/file),check_existing=True)
            w,h=img.size
            pix=np.empty(w*h*4,dtype=np.float32)
            img.pixels.foreach_get(pix)
            uv=np.array([tuple(l.uv) for l in mesh.uv_layers.active.data])
            xy=(uv[[tuple(f.loops) for f in tris]].mean(1)*[w,h]).astype(int)
            rgb=pix.reshape(h,w,4)[xy[:,1]%h,xy[:,0]%w,:3]
            rgb=np.where(rgb<=.0031308,12.92*rgb,1.055*np.maximum(rgb,0)**(1/2.4)-.055)
            c=np.rint(np.clip(rgb,0,1)*63).astype(int) @ [4096,64,1]
            faces=np.column_stack((faces,c))
            p['couleur']=np.rint(np.clip(rgb.mean(0),0,1)*255).astype(int).tolist()
        p['f']=faces.flatten().tolist()
    del d['atlas']
    (out/(d['arme']+'.json')).write_text(json.dumps(d,separators=(',',':')),'utf8')
    print(d['arme'],len(d['pieces']),sum(len(p['v'])//3 for p in d['pieces'].values()))
