# Cuit les textures d'un ou plusieurs atlas. Un passage court par atlas, pour rendre vite la carte graphique.
#   lancer.ps1 -Script outils\texturer.py -Arguments roblox\54C-azote,carter[,taille]
import bpy, sys, os, random, time, json
sys.dont_write_bytecode = True; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from alleger import charger_recette, charger_arme, visibles, construire, verifier
from cuisson import cuire_atlas, carte_graphique
import bmesh
from mathutils import Vector
def garder_faces(o, nom_a, v):
    bm = bmesh.new(); bm.from_mesh(o.data); k = bm.faces.layers.int[nom_a]; bmesh.ops.delete(bm, geom=[f for f in bm.faces if f[k] != v], context='FACES'); bm.to_mesh(o.data); bm.free()
def oter_faces(o, nom_a, v):
    bm = bmesh.new(); bm.from_mesh(o.data); k = bm.faces.layers.int[nom_a]; bmesh.ops.delete(bm, geom=[f for f in bm.faces if f[k] == v], context='FACES'); bm.to_mesh(o.data); bm.free()
def boite(o): P = [o.matrix_world @ Vector(c) for c in o.bound_box]; return [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]
def isoler(H, utiles, dist=.40):
    """Cache les morceaux trop loin pour salir la piece (l'ombre des creux porte a 0,35 au plus). Meme image, chargement plus court."""
    B = {h: boite(h) for h in H}; U = [B[u] for u in utiles]; n = 0
    for h in H: a, b = B[h]; h.hide_render = not any(all(a[i]-dist < y[i] and b[i]+dist > x[i] for i in range(3)) for x, y in U); n += h.hide_render
    return n
def grouper(D, marge=.10):
    """Blender interroge les objets un par un pour chaque pixel : on les reunit en quelques blocs, avant la cuisson.
    Deux objets qui se touchent restent dans des blocs differents : l'usure des aretes se calcule objet par objet."""
    dg = bpy.context.evaluated_depsgraph_get(); B = [boite(h) for h in D]; blocs = []
    for k, (a, b) in enumerate(B):
        for g in blocs:
            if all(any(a[i]-marge > B[q][1][i] or b[i]+marge < B[q][0][i] for i in range(3)) for q in g): g.append(k); break
        else: blocs.append([k])
    mes = []
    for h in D:
        me = bpy.data.meshes.new_from_object(h.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.transform(h.matrix_world)
        if h.matrix_world.determinant() < 0: me.flip_normals()
        mes.append(me)
    R_ = []
    for g in blocs:
        O = []
        for k in g: o = bpy.data.objects.new('bloc', mes[k]); bpy.context.scene.collection.objects.link(o); O.append(o)
        for s in list(bpy.context.selected_objects): s.select_set(False)
        for o in O: o.select_set(True)
        bpy.context.view_layer.objects.active = O[0]
        if len(O) > 1: bpy.ops.object.join()
        R_.append(bpy.context.view_layer.objects.active)
    for h in D: h.hide_render = True
    return R_
if __name__ == '__main__':
    a = sys.argv[sys.argv.index('--')+1:]; d = os.path.abspath(a[0]); t0 = time.time(); R = charger_recette(d); verifier(d, R); arme = charger_arme(R); construire(arme, R.FONCTION, R.GRAINE); H = visibles(); hasattr(R, 'avant_cuisson') and R.avant_cuisson(H); assert len(H) == R.NOMBRE
    fc = os.path.join(d, 'camera.json')
    if not os.path.exists(fc): c, p, f = arme.cadrer(*([R.CAM] if hasattr(R, 'CAM') else [arme.CAM] if hasattr(arme, 'CAM') else [])); json.dump(dict(cible=list(c), cam=list(p), focale=f), open(fc, 'w'))
    sortie = os.path.join(d, 'textures' if len(a) < 4 else os.environ.get('ESSAI', 'essai')); bas = {}      # 4e parametre 'cpu' : essai miniature sans carte graphique
    for n in a[1].split('+'):
        with bpy.data.libraries.load(os.path.join(d, 'uv', n+'.blend')) as (src, dst): dst.objects = ['atlas_'+n]
        bas[n] = dst.objects[0]
    g = 'CPU' if len(a) > 3 else carte_graphique(); t1 = time.time()
    for nom in a[1].split('+'):
        T = int(a[2]) if len(a) > 2 else R.TAILLES.get(nom, R.TAILLE); passes = []; parts = []; o0 = bas[nom]; cl = sorted({x.value for x in o0.data.attributes['classe'].data})
        P = list(R.PIECES); seules = [p for p in getattr(R, 'SEPARER', ()) if R.PIECES[p]['atlas'] == nom]      # piece mobile posee contre une autre (aiguille sur cadran) : cuite a part, sinon elle est peinte dessus
        for c in cl:
            for s in [None]+seules:
                o = o0.copy(); o.data = o0.data.copy(); bpy.context.scene.collection.objects.link(o)
                if 'double' in o.data.attributes: garder_faces(o, 'double', 0)      # une seule des pieces identiques est cuite
                if len(cl) > 1: garder_faces(o, 'classe', c)
                if s: garder_faces(o, 'piece', P.index(s))
                else: [oter_faces(o, 'piece', P.index(p)) for p in seules]
                D = [h for i, h in enumerate(H) if R.piece(i) and R.PIECES[R.piece(i)]['atlas'] == nom and R.classe(i, h.name) == c and (R.piece(i) == s if s else R.piece(i) not in seules)]
                if len(o.data.polygons) and D: passes.append((o, D, R.CAGES[c])); parts.append(s)
                else: bpy.data.objects.remove(o)
        loin = isoler([h for i, h in enumerate(H) if R.piece(i)], [h for _, D, _ in passes for h in D])
        for i, h in enumerate(H): h.hide_render = h.hide_render or not R.piece(i)
        
        blocs = 0
        if os.environ.get('GROUPER', '1') == '1':
            vieux = [D for _, D, _ in passes]; passes = [(o, grouper(D), c) for o, D, c in passes]; blocs = sum(len(D) for _, D, _ in passes)
        alpha = next((p['alpha'] for p in R.PIECES.values() if p['atlas'] == nom and p.get('alpha')), None); t = time.time()
        r = cuire_atlas(passes, sortie, nom, T, 1 if len(a) > 3 else 16, opacite=alpha, retouche=getattr(R, 'RETOUCHES', {}).get(nom), cacher={o: [h for (_, D, _), q in zip(passes, parts) if q and q != s for h in D] for (o, _, _), s in zip(passes, parts)})
        json.dump(dict(force=r.get('force', 0), teinte=r.get('teinte', [1,1,1]), cartes=sorted(k for k in r if k not in ('force','rempli','teinte'))), open(os.path.join(sortie, nom+'.json'), 'w'))
        print('CTRL %-11s %d px  %3.0f s  lumiere %.2f  touche %.0f %%  caches %d' % (nom, T, time.time()-t, r.get('force', 0), r['rempli']*100, loin), 'blocs', blocs, flush=True)
        for _, D, _ in passes if blocs else ():
            for h in D: bpy.data.objects.remove(h)
        for h in H: h.hide_render = False
    print('CTRL', g, 'scene %.0f s, total %.0f s' % (t1-t0, time.time()-t0))
