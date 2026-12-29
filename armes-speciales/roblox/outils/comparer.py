# Rend la version legere avec la camera et les lumieres de l'original, puis colle les deux images (original en haut).
#   lancer.ps1 -Script outils\comparer.py -Arguments roblox\54C-azote,960,24          angle de l'image validee
#   ... roblox\54C-azote,960,16,joueur          vue du joueur : les deux modeles sont rendus
import bpy, sys, os, json
import numpy as np
sys.dont_write_bytecode = True; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from mathutils import Vector
from alleger import charger_recette, charger_arme, construire, RACINE
a = sys.argv[sys.argv.index('--')+1:]; d = os.path.abspath(a[0]); L = int(a[1]); H = L*9//16; vue = a[3] if len(a) > 3 else ''; R = charger_recette(d); arme = charger_arme(R); c = json.load(open(os.path.join(d, 'camera.json')))
s = os.path.join(d, 'rendus'); os.makedirs(s, exist_ok=True); f = os.path.join(s, 'leger%s.png' % vue); ref = os.path.join(RACINE, R.REFERENCE)
def miroir():
    from mathutils import Matrix
    bpy.context.view_layer.update(); S = Matrix.Diagonal((1,-1,1,1))
    for o in [o for o in bpy.context.scene.objects if o.parent is None]: o.matrix_world = S @ o.matrix_world
    bpy.context.view_layer.update()
def viser(sortie):      # meme studio, camera deplacee ensuite, sans flou
    p, v, foc = R.JOUEUR; arme.studio(Vector(c['cible']), [(Vector(c['cam']), 50, os.path.join(bpy.app.tempdir, 'jete.png'))], 1, (64, 36)); sc = bpy.context.scene; sc.cycles.samples = int(a[2]); sc.render.resolution_x, sc.render.resolution_y = L, H
    k = sc.camera; k.data.lens = foc; k.location = p; k.rotation_euler = (Vector(v)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath = sortie; bpy.ops.render.render(write_still=True)
def tourner(sortie, ci, cam, foc, o):      # vue du cote gauche sans miroir : lumieres et fond passent derriere, comme le faisait l'ancien 57B/arme.py (arme retiree)
    from mathutils import Matrix
    arme.studio(ci, [(cam, foc, os.path.join(bpy.app.tempdir, 'jete.png'))], 1, (64, 36)); sc = bpy.context.scene; sc.cycles.samples = int(a[2]); sc.render.resolution_x, sc.render.resolution_y = L, H
    T_ = Matrix.Translation(ci) @ Matrix.Rotation(np.pi, 4, 'Z') @ Matrix.Translation(-Vector(ci)); ob = [q for q in sc.objects if q.type == 'LIGHT' or (q.type == 'MESH' and q.data.materials and q.data.materials[0] and q.data.materials[0].name.startswith('fond'))]
    for q in ob: q.matrix_world = T_ @ q.matrix_world
    v = Vector(o['tourner']).normalized(); k = sc.camera; k.location = Vector(ci)+v*(Vector(cam)-Vector(ci)).length; k.rotation_euler = (-v).to_track_quat('-Z','Y').to_euler(); k.data.lens = foc*o.get('zoom', 1); sc.render.filepath = sortie; bpy.ops.render.render(write_still=True)
off = getattr(R, 'REFERENCES', {}).get(vue)      # vue officielle de l'arme : scene en miroir puis image retournee, comme dans arme.py
if off:
    construire(arme, R.FONCTION, R.GRAINE); None if 'tourner' in off or 'direct' in off else miroir(); CAD = off['direct'](arme) if 'direct' in off else arme.cadrer(**({'d': off['d']} if 'd' in off else {}))
    if 'image' in off: ref = os.path.join(RACINE, off['image'])
    else:
        ref = os.path.join(s, 'original%s.png' % vue)
        if not os.path.exists(ref) or os.path.getmtime(ref) < os.path.getmtime(os.path.join(RACINE, R.ARME, 'arme.py')): tourner(ref, *CAD, off)
elif vue:
    ref = os.path.join(s, 'original%s.png' % vue)
    if not os.path.exists(ref) or os.path.getmtime(ref) < os.path.getmtime(os.path.join(RACINE, R.ARME, 'arme.py')): construire(arme, R.FONCTION, R.GRAINE); viser(ref)
bpy.ops.wm.open_mainfile(filepath=os.path.join(d, 'roblox.blend')); fe = os.path.join(d, 'effets.blend')
if os.path.exists(fe):      # memes arcs et lampes que l'original, pour comparer a lumiere egale
    with bpy.data.libraries.load(fe) as (s0, r0): r0.objects = s0.objects
    [bpy.context.scene.collection.objects.link(o) for o in r0.objects if o and not o.users_collection]
if off and 'tourner' in off: tourner(f, *CAD, off)
elif off and 'direct' in off: arme.studio(Vector(c['cible']), [(CAD[0], CAD[1], f, *CAD[2:])], int(a[2]), (L, H))      # vraie camera, sans miroir
elif off:
    miroir(); ci, cam, foc = CAD; R.decor(arme, vue, ci, cam); arme.studio(tuple(off.get('centre', ci)), [(cam, foc*off.get('zoom', 1), f, ci)], int(a[2]), (L, H)); im = bpy.data.images.load(f); im.colorspace_settings.name = 'Non-Color'; q = np.empty(L*H*4, np.float32); im.pixels.foreach_get(q)
    j = bpy.data.images.new('r', L, H, is_data=True); j.pixels.foreach_set(q.reshape(H, L, 4)[:, ::-1].ravel()); j.filepath_raw = f; j.file_format = 'PNG'; j.save(); bpy.data.images.remove(im)
elif vue: viser(f)
else: arme.studio(Vector(c['cible']), [(Vector(c['cam']), c['focale'], f)], int(a[2]), (L, H))
if hasattr(R, 'apres') and (off or not vue): R.apres(arme, f)
def lire(p):
    i = bpy.data.images.load(p); i.colorspace_settings.name = 'Non-Color'
    if i.size[0] != L: i.scale(L, H)
    q = np.empty(L*H*4, np.float32); i.pixels.foreach_get(q); return q.reshape(H, L, 4)
def poser(q, p): i = bpy.data.images.new('x', q.shape[1], q.shape[0], is_data=True); i.pixels.foreach_set(np.ascontiguousarray(q, np.float32).ravel()); i.filepath_raw = p; i.file_format = 'PNG'; i.save()
o = lire(ref); l = lire(f); b = np.zeros((6, L, 4), np.float32); b[..., 3] = 1; poser(np.concatenate([l, b, o], 0), os.path.join(s, 'comparaison%s.png' % vue))
e = np.abs(o[..., :3]-l[..., :3]).mean(-1); g = [m[..., :3].max(-1) > .20 for m in (o, l)]; print('CTRL %s silhouette commune %.1f %%  ecart moyen sur l arme %.3f' % (vue, 100*(g[0]&g[1]).sum()/(g[0]|g[1]).sum(), e[g[0]|g[1]].mean()))
