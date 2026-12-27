# Deplie les UV d'un atlas de leger.blend -> uv/<atlas>.blend. Un processus par atlas : ils tournent en parallele (deplier.ps1).
# Les morceaux que personne ne peut voir (dos des pieces, interieurs) sont reduits pour laisser la place au reste.
import bpy, bmesh, sys, os, math, time
from mathutils import Vector
from mathutils.bvhtree import BVHTree
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from alleger import charger_recette, poser_copies
d, nom = sys.argv[sys.argv.index('--')+1:][:2]; d = os.path.abspath(d); t = time.time(); R = charger_recette(d)
clairs = {p['atlas'] for p in R.PIECES.values() if p.get('verre') or p.get('alpha') or p.get('uni') or p.get('interieur')}; bpy.ops.wm.read_factory_settings(use_empty=True)
with bpy.data.libraries.load(os.path.join(d, 'leger.blend')) as (s, r): r.objects = [n for n in s.objects if n.startswith('atlas_')]
T = {o.name[6:]: o for o in r.objects}; o = T[nom]; bpy.context.scene.collection.objects.link(o); o.select_set(True); bpy.context.view_layer.objects.active = o
if all(p.get('verre') or p.get('uni') for p in R.PIECES.values() if p['atlas'] == nom):      # couleur unie : pas de texture, UV rapides
    bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60)); bpy.ops.object.mode_set(mode='OBJECT'); os.makedirs(os.path.join(d, 'uv'), exist_ok=True); bpy.data.libraries.write(os.path.join(d, 'uv', nom+'.blend'), {o}); print('CTRL uv %-11s couleur unie' % nom); sys.exit(0)
V, F = [], []
for k, q in T.items():
    if k in clairs: continue
    b = len(V); V += [v.co.copy() for v in q.data.vertices]; F += [[b+i for i in p.vertices] for p in q.data.polygons]
arbre = BVHTree.FromPolygons(V, F); N = 64; D = []
for i in range(N): z = 1-(2*i+1)/N; a = i*2.399963; s_ = math.sqrt(1-z*z); D.append(Vector((s_*math.cos(a), s_*math.sin(a), z)))
def vue(p, me):
    c = p.center; n = p.normal
    S = [me.vertices[i].co for i in p.vertices]      # .98 : cadre dont seul le bord depasse (plaques du Gyroscope)
    for q in [c]+[c.lerp(s, .8) for s in S]+[c.lerp(s, .98) for s in S]+[c.lerp((s+S[k-1])/2, .98) for k, s in enumerate(S)]:
        for v in D:
            if v.dot(n) > .12 and arbre.ray_cast(q+n*.002, v)[0] is None: return True
    return False
# pieces identiques : elles partagent la meme place dans l'image, la mieux vue sert de modele
import numpy as np
me = o.data; A_ = lambda n: np.array([x.value for x in me.attributes[n].data]) if n in me.attributes else np.zeros(len(me.polygons), int)
num, grp = A_('num'), A_('groupe'); aire = np.array([p.area for p in me.polygons]); par_num = {}; ens = {}; copies = {}
for i, (n, g) in enumerate(zip(num, grp)):
    if g: par_num.setdefault((n, g), []).append(i)
for (n, g), I in par_num.items():
    for m in ens.setdefault((g, len(I)), []):
        if np.all(np.abs(aire[I]-aire[m[0]]) < .04*aire[m[0]]+1e-6) and all(len(me.polygons[a].vertices) == len(me.polygons[b].vertices) for a, b in zip(I, m[0])): m.append(I); break
    else: ens[(g, len(I))].append([I])
cote = lambda I: sum(me.polygons[i].center.y*aire[i] for i in I)/sum(aire[I])
refus = []
for L_ in ens.values():
    for m in L_:
        if len(m) < 2: continue
        q = {id(I): np.array([vue(me.polygons[i], me) for i in I]) for I in m}; v = {id(I): float(aire[I][q[id(I)]].sum()) for I in m}; m.sort(key=lambda I: -v[id(I)]+.02*max(v.values())*cote(I)); modeles = []
        for I in m:      # copie decalee au lieu d'etre retournee : sa face visible est la face cachee du modele, elle garde alors sa propre place
            for M_ in modeles:
                if aire[I][q[id(I)] & ~q[id(M_)]].sum() <= .15*v[id(I)]+1e-9: copies.update(zip(I, M_)); break
            else:
                if modeles: refus.append((int(num[I[0]]), int(num[modeles[0][0]]), round(v[id(I)], 3)))
                modeles.append(I)
if os.environ.get('AUDIT'): print('CTRL %-11s a refaire : %.2f sur %.2f vus' % (nom, sum(r[2] for r in refus), sum(aire)), refus[:14], len(refus)); sys.exit(0)

cache = [True if i in copies else not vue(p, o.data) for i, p in enumerate(o.data.polygons)]; t0 = time.time()
for i in copies: me.polygons[i].hide = True
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(angle_limit=math.radians(60), island_margin=0, area_weight=0, correct_aspect=False, scale_to_bounds=False)
bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.average_islands_scale(); bpy.ops.object.mode_set(mode='OBJECT')
bm = bmesh.new(); bm.from_mesh(o.data); L = bm.loops.layers.uv.active; bm.faces.ensure_lookup_table(); fait = set(); petits = 0; coupes = 0
ech = sum(f.calc_area() for f in bm.faces if not f.hide)/max(1e-9, sum(abs(sum(l[L].uv.cross(l.link_loop_next[L].uv) for l in f.loops))/2 for f in bm.faces if not f.hide))      # surface reelle par surface d'UV
LONG = .8*math.sqrt(sum(f.calc_area() for f in bm.faces if not f.hide)/max(1e-9, ech)) if getattr(R, 'COUPER_LONG', False) else 1e9      # bande plus longue que l'image : elle imposerait son echelle a tout l'atlas
def decouper(ile, niveau=0):
    """Un anneau ou une longue barre courbe laisse un grand vide dans l'image : on le coupe en deux tant que le vide est gros."""
    C = np.array([sum((l[L].uv for l in f.loops), Vector((0,0)))/len(f.loops) for f in ile]); P = np.array([l[L].uv[:] for f in ile for l in f.loops]); A = sum(abs(sum(l[L].uv.cross(l.link_loop_next[L].uv) for l in f.loops))/2 for f in ile)
    _, ax = np.linalg.eigh(np.cov((P-P.mean(0)).T)); q = P @ ax; e = q.max(0)-q.min(0); vide = e[0]*e[1]-A
    if len(ile) < 4 or niveau > 4 or max(e) < LONG and (A > .5*e[0]*e[1] or vide*ech < .03): return [ile]
    c = C @ ax[:, int(e[1] >= e[0])]; m = np.median(c); a, b = [f for f, x in zip(ile, c) if x <= m], [f for f, x in zip(ile, c) if x > m]
    return [ile] if not a or not b else decouper(a, niveau+1)+decouper(b, niveau+1)
for f0 in bm.faces:
    if f0.index in fait or f0.hide: continue
    ile = [f0]; fait.add(f0.index)
    for f in ile:
        for l in f.loops:
            for m in l.edge.link_loops:
                if m.face.index not in fait and (m[L].uv-l.link_loop_next[L].uv).length < 1e-5 and (m.link_loop_next[L].uv-l[L].uv).length < 1e-5: fait.add(m.face.index); ile.append(m.face)
    if all(cache[f.index] for f in ile):
        petits += 1; P = [l for f in ile for l in f.loops]; c = sum((l[L].uv for l in P), Vector((0,0)))/len(P)
        for l in P: l[L].uv = c+(l[L].uv-c)*.15
        continue
    M_ = decouper(ile)
    if len(M_) > 1:
        for g in M_:
            coupes += 1; dec = Vector((4+(coupes%40)*4, 4+(coupes//40)*4))
            for f in g:
                for l in f.loops: l[L].uv = l[L].uv+dec
bm.to_mesh(o.data); bm.free(); t1 = time.time()
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.select_all(action='SELECT'); bpy.ops.uv.pack_islands(margin_method='FRACTION', margin=.003, rotate=True, rotate_method='AXIS_ALIGNED', shape_method='CONVEX'); bpy.ops.object.mode_set(mode='OBJECT')
U = o.data.uv_layers[0].data; at = o.data.attributes.new('double', 'INT', 'FACE')
for i, j in copies.items():
    at.data[i].value = 1; o.data.polygons[i].hide = False
secours = poser_copies(o.data, copies)
me = o.data; uv = me.uv_layers[0].data; S = A = 0
for i, p in enumerate(me.polygons):
    if cache[i]: continue
    u = [uv[k].uv for k in p.loop_indices]; S += abs(sum(u[j].cross(u[(j+1)%len(u)]) for j in range(len(u))))/2; A += p.area
os.makedirs(os.path.join(d, 'uv'), exist_ok=True); bpy.data.libraries.write(os.path.join(d, 'uv', nom+'.blend'), {o})
print('CTRL uv %-11s vu %5.1f sur %5.1f  rempli %2.0f %%  %4.0f px/unite en 1024  iles reduites %d  coupes %d  faces partagees %d (%d au juge)  (%.0f+%.0f+%.0f s)' % (nom, A, sum(p.area for p in me.polygons), S*100, math.sqrt(S/A)*1024, petits, coupes, len(copies), secours, t0-t, t1-t0, time.time()-t1))
