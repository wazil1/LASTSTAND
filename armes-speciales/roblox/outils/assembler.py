# Assemble l'arme : decoupe les atlas en MeshParts nommes, pivots, points d'attache, matieres facon Roblox -> .glb, .fbx et roblox.blend. Sans carte graphique.
#   blender -b --factory-startup --python assembler.py -- roblox/54C-azote
import bpy, bmesh, sys, os, json, math
sys.dont_write_bytecode = True; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from mathutils import Vector, Matrix
from alleger import charger_recette, verifier
from texturer import garder_faces
from controle import controler
from retouches import retoucher
d = os.path.abspath(sys.argv[sys.argv.index('--')+1]); R = charger_recette(d); verifier(d, R); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; noms = list(R.PIECES); T = os.path.join(d, 'textures'); retoucher(d, R)

def matiere(nom, p):
    """Seulement ce que SurfaceAppearance sait faire : couleur, normale, rugosite, metal, masque lumineux, alpha."""
    m = bpy.data.materials.new(nom); m.use_nodes = True; t = m.node_tree; b = t.nodes['Principled BSDF']; m.use_backface_culling = not p.get('ouvert')
    if p.get('verre'):
        b.inputs['Base Color'].default_value = (.10,.22,.30,1); b.inputs['Roughness'].default_value = .06; b.inputs['Alpha'].default_value = .10; return m
    if p.get('uni'):      # couleur unie qui eclaire (vapeur) : Neon + Transparency dans Roblox
        c, f, al = p['uni']; b.inputs['Base Color'].default_value = (0,0,0,1); b.inputs['Emission Color'].default_value = (*c,1); b.inputs['Emission Strength'].default_value = f; b.inputs['Alpha'].default_value = al; b.inputs['Specular IOR Level'].default_value = 0; return m      # Neon : aucun reflet
    infos = json.load(open(os.path.join(T, nom+'.json')))
    def im(c):
        n = t.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(os.path.join(T, '%s_%s.png' % (nom, c)), check_existing=True); n.image.colorspace_settings.name = 'sRGB' if c == 'couleur' else 'Non-Color'; return n
    c = im('couleur'); t.links.new(c.outputs[0], b.inputs['Base Color'])
    if p.get('alpha'): c.image.alpha_mode = 'CHANNEL_PACKED'; t.links.new(c.outputs[1], b.inputs['Alpha'])
    t.links.new(im('rugosite').outputs[0], b.inputs['Roughness']); t.links.new(im('metal').outputs[0], b.inputs['Metallic'])
    n = t.nodes.new('ShaderNodeNormalMap'); t.links.new(im('normale').outputs[0], n.inputs['Color']); t.links.new(n.outputs[0], b.inputs['Normal'])
    if 'lumiere' in infos['cartes']: x = t.nodes.new('ShaderNodeVectorMath'); x.operation = 'MULTIPLY'; x.inputs[1].default_value = infos.get('teinte', (1,1,1)); t.links.new(im('lumiere').outputs[0], x.inputs[0]); y = t.nodes.new('ShaderNodeVectorMath'); y.operation = 'MULTIPLY'; t.links.new(x.outputs[0], y.inputs[0]); t.links.new(c.outputs[0], y.inputs[1]); t.links.new(y.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = infos['force']
    return m
def fermer(me):
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6); b = [e for e in bm.edges if e.is_boundary]
    if b: bmesh.ops.holes_fill(bm, edges=b, sides=0)
    r = {v for e in bm.edges if e.is_boundary for v in e.verts}
    if r: bmesh.ops.remove_doubles(bm, verts=list(r), dist=.002); bmesh.ops.holes_fill(bm, edges=[e for e in bm.edges if e.is_boundary], sides=0)      # deux bords presque confondus : on les soude
    vu = set()      # disque plat isole (bout de cable detache par la reduction) : il ne sert a rien
    for f0 in {f for e in bm.edges if e.is_boundary for f in e.link_faces}:
        if f0 in vu: continue
        ile = [f0]; vu.add(f0)
        for f in ile:
            for e in f.edges:
                for g in e.link_faces:
                    if g not in vu: vu.add(g); ile.append(g)
        if len(ile) < 40 and all(abs(f.normal.dot(f0.normal)) > .999 for f in ile): bmesh.ops.delete(bm, geom=ile, context='FACES')
    r = [e for e in bm.edges if e.is_boundary]
    if 0 < len(r) < 4: bmesh.ops.collapse(bm, edges=r)      # une arete seule, reste d'un triangle ecrase
    if b: bm.to_mesh(me)
    bm.free()
def ajoute(a, nom, f):
    """Piece qui n'existe pas dans l'original (R.AJOUTS) : f(bm) la dessine. Remplace un effet que Roblox n'a pas."""
    me = bpy.data.meshes.new('atlas_'+a); bm = bmesh.new(); bm.loops.layers.uv.new('UVMap'); f(bm, bmesh, Matrix); k = bm.faces.layers.int.new('piece')
    for q in bm.faces: q[k] = noms.index(nom); q.smooth = True
    bm.to_mesh(me); bm.free(); return bpy.data.objects.new('atlas_'+a, me)
mats = {}; O = {}
for a in {p['atlas'] for p in R.PIECES.values()}:
    neuf = next((n for n in getattr(R, 'AJOUTS', {}) if R.PIECES[n]['atlas'] == a), None)
    if neuf: src = ajoute(a, neuf, R.AJOUTS[neuf])
    else:
        with bpy.data.libraries.load(os.path.join(d, 'uv', a+'.blend')) as (s, r): r.objects = ['atlas_'+a]
        src = r.objects[0]
    for nom, p in R.PIECES.items():
        if p['atlas'] != a: continue
        if a not in mats: mats[a] = matiere(a, p)
        o = src.copy(); o.data = src.data.copy(); o.name = nom; o.data.name = nom; sc.collection.objects.link(o); garder_faces(o, 'piece', noms.index(nom)); None if p.get('ouvert') else fermer(o.data); g = getattr(R, 'GROSSIR', {}).get(nom); None if not g else o.data.transform(Matrix.Translation(Vector(g[1])) @ Matrix.Diagonal((*g[0], 1)) @ Matrix.Translation(-Vector(g[1]))); o.data.materials.clear(); o.data.materials.append(mats[a])
        for x in ('piece','classe','num','groupe','double'):
            if x in o.data.attributes: o.data.attributes.remove(o.data.attributes[x])
        o.data.uv_layers[0].name = 'UVMap'; O[nom] = o; o['ouvert'] = int(bool(p.get('ouvert')))
    bpy.data.objects.remove(src)
P = [v.co for o in O.values() for v in o.data.vertices]; centre = (Vector([min(p[i] for p in P) for i in range(3)])+Vector([max(p[i] for p in P) for i in range(3)]))/2
rac = bpy.data.objects.new('Arme', None); sc.collection.objects.link(rac); rac.location = centre
for nom, o in O.items(): pv = Vector(R.PIECES[nom].get('pivot') or centre); o.data.transform(Matrix.Translation(-pv)); o.location = pv
for nom, p in R.ATTACHES.items(): e = bpy.data.objects.new(nom+'_Att', None); sc.collection.objects.link(e); e.location = p; e.empty_display_size = .1; O[nom+'_Att'] = e
bpy.context.view_layer.update()
for o in O.values(): o.parent = rac; o.matrix_parent_inverse = rac.matrix_world.inverted()
bpy.context.view_layer.update(); L, E = controler([o for o in O.values()]); print('\n'.join('CTRL '+x for x in L)); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(d, 'roblox.blend'))
# export : bouche vers l'avant de Roblox (-Z), soit +Y dans Blender
rac.matrix_world = Matrix.Rotation(math.pi/2, 4, 'Z'); bpy.context.view_layer.update(); f = os.path.join(d, os.path.basename(d))
bpy.ops.export_scene.gltf(filepath=f+'.glb', export_format='GLB', export_tangents=True, export_apply=False, export_image_format='AUTO')
bpy.ops.export_scene.fbx(filepath=f+'.fbx', use_tspace=True, path_mode='COPY', embed_textures=True, object_types={'MESH','EMPTY'}, axis_forward='-Z', axis_up='Y', bake_anim=False)
for e in ('.glb','.fbx'): print('CTRL %s %.1f Mo' % (e, os.path.getsize(f+e)/1048576))
