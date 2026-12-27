# Essai des outils sur des formes simples (cube, tube), jamais sur une arme.
import bpy, sys, os, math
ICI = os.path.dirname(os.path.abspath(__file__)); sys.dont_write_bytecode = True; sys.path.insert(0, ICI)
from cuisson import cuire
from controle import controler
import numpy as np
d = sys.argv[sys.argv.index('--')+1]; os.makedirs(d, exist_ok=True); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene
def principled(nom, col, met, rug, emi=0):
    m = bpy.data.materials.new(nom); m.use_nodes = True; p = m.node_tree.nodes['Principled BSDF']; p.inputs['Base Color'].default_value = (*col, 1); p.inputs['Metallic'].default_value = met; p.inputs['Roughness'].default_value = rug
    p.inputs['Emission Color'].default_value = (*col, 1); p.inputs['Emission Strength'].default_value = emi; return m
# cube metal rouge melange a 50 % avec un isolant bleu : verifie les melanges ; tube lumineux en courbe : verifie les courbes
m = principled('melange', (.8, .1, .1), 1, .2); t = m.node_tree; p2 = t.nodes.new('ShaderNodeBsdfPrincipled'); p2.inputs['Base Color'].default_value = (.1, .1, .8, 1); p2.inputs['Metallic'].default_value = 0; p2.inputs['Roughness'].default_value = .6
x = t.nodes.new('ShaderNodeMixShader'); x.inputs[0].default_value = .5; o_ = t.nodes['Material Output']; t.links.new(t.nodes['Principled BSDF'].outputs[0], x.inputs[1]); t.links.new(p2.outputs[0], x.inputs[2]); t.links.new(x.outputs[0], o_.inputs[0])
bpy.ops.mesh.primitive_cube_add(size=1); haut = bpy.context.object; haut.data.materials.append(m)
cu = bpy.data.curves.new('tube', 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = .06; s = cu.splines.new('POLY'); s.points.add(1); s.points[0].co = (-.4, 0, .47, 1); s.points[1].co = (.4, 0, .47, 1); tube = bpy.data.objects.new('tube', cu); sc.collection.objects.link(tube); cu.materials.append(principled('lum', (.1, .9, .3), 0, .4, 3))
bpy.ops.mesh.primitive_cube_add(size=1); bas = bpy.context.object; bas.name = 'Essai'
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(island_margin=.03); bpy.ops.object.mode_set(mode='OBJECT')
r = cuire(bas, [haut, tube], d, 'essai', 256, 4, .06); print('ESSAI cartes', sorted(r), 'force %.2f' % r.get('force', 0))
def lire(k): i = bpy.data.images.load(r[k]); i.colorspace_settings.name = 'Non-Color'; a = np.empty(256*256*4, np.float32); i.pixels.foreach_get(a); return a.reshape(-1, 4)[:, :3]
lin = lambda v: ((v+.055)/1.055)**2.4 if v > .04045 else v/12.92
c = np.median(lire('couleur')[lire('couleur').sum(1) > .05], 0); print('ESSAI couleur', [round(float(lin(v)), 2) for v in c], 'attendu [0.45, 0.10, 0.45]')
for k, a in (('metal', .5), ('rugosite', .4)): v = lire(k)[:, 0]; print('ESSAI', k, round(float(np.median(v[v > .05])), 2), 'attendu', a)
e = lire('lumiere'); print('ESSAI lumiere max', e.max(0).round(2), 'part allumee %.3f' % (e[:, 1] > .5).mean()); nm = lire('normale'); print('ESSAI normale mediane', np.median(nm[nm.sum(1) > .1], 0).round(2), 'relief', round(float(nm[:, :2].std()), 3))
print('ESSAI matieres intactes', haut.data.materials[0] is m, len(bpy.data.materials))
for o in (haut, tube): bpy.data.objects.remove(o)
f = os.path.join(d, 'essai.glb'); bpy.ops.export_scene.gltf(filepath=f, export_format='GLB', export_tangents=True); bpy.ops.export_scene.fbx(filepath=f[:-3]+'fbx'); L, E = controler([bas]); print('\n'.join('CTRL '+q for q in L))
