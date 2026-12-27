# Controle d'un fichier .glb ou .fbx avant tout envoi. Ne modifie rien.
#   blender -b --factory-startup --python controle.py -- fichier.glb
import bpy, bmesh, sys, os
MAX_TRI = 20000
def controler(objets):
    """Rend (lignes, erreurs)."""
    L, E = [], []; noms = set()
    for o in objets:
        if o.type != 'MESH': continue
        me = o.data; me.calc_loop_triangles(); n = len(me.loop_triangles); bm = bmesh.new(); bm.from_mesh(me)
        bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6)      # l'export coupe les sommets aux coutures d'UV
        ouv = sum(1 for e in bm.edges if e.is_boundary or e.is_wire)      # deux coques fermees qui se touchent ne sont pas un trou
        bm.free(); mats = len({p.material_index for p in me.polygons}); uv = me.uv_layers.active; pb = []
        if n > MAX_TRI: pb.append('trop de triangles')
        if ouv and not o.get('ouvert'): pb.append('%d aretes ouvertes' % ouv)
        if mats > 1: pb.append('%d matieres' % mats)
        if len(me.uv_layers) != 1: pb.append('%d jeux d UV' % len(me.uv_layers))
        if uv and any(not -1e-4 <= c <= 1.0001 for d in uv.data for c in d.uv): pb.append('UV hors 0-1')
        if min(o.matrix_world.to_scale()) < 0: pb.append('echelle negative')
        nom = o.name.split('.')[0]
        if nom in noms: pb.append('nom en double')
        noms.add(nom); L.append('%-28s %6d tri  pivot (%.2f %.2f %.2f)  %s' % (o.name, n, *o.matrix_world.translation, 'ok' if not pb else ' / '.join(pb))); E += ['%s : %s' % (o.name, p) for p in pb]
    L.append('TOTAL %d tri, %d pieces, %d a corriger' % (sum(len(o.data.loop_triangles) for o in objets if o.type == 'MESH'), sum(o.type == 'MESH' for o in objets), len(E))); return L, E
if __name__ == '__main__':
    f = sys.argv[sys.argv.index('--')+1]; bpy.ops.wm.read_factory_settings(use_empty=True)
    (bpy.ops.import_scene.fbx if f.lower().endswith('.fbx') else bpy.ops.import_scene.gltf)(filepath=f)
    L, E = controler(list(bpy.context.scene.objects)); print('\n'.join('CTRL '+x for x in L)); print('CTRL poids %.1f Mo' % (os.path.getsize(f)/1048576))
