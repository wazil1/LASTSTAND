# Version legere d'une arme : on relance le meme arme.py avec des formes de base plus simples.
# L'ordre de creation ne change pas : le morceau n de la version legere correspond au morceau n de l'original.
#   blender -b --factory-startup --python alleger.py -- roblox/54C-azote        -> leger.blend + tableau des triangles
import bpy, bmesh, sys, os, math, random, importlib.util
sys.dont_write_bytecode = True
from mathutils import Vector
RACINE = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

def charger_recette(dossier):
    s = importlib.util.spec_from_file_location('recette', os.path.join(dossier, 'recette.py')); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def empreinte(R):
    """Resume des scripts de l'arme : s'il change en route, on ne melange pas deux versions."""
    import glob, hashlib; h = hashlib.sha256(); a = os.path.join(RACINE, R.ARME)
    for f in [os.path.join(a, 'arme.py')]+sorted(glob.glob(os.path.join(a, 'commun', '*.py')))+[os.path.join(a, m+'.py') for m in getattr(R, 'MODULES', ())]: h.update(os.path.basename(f).encode()); h.update(open(f, 'rb').read())
    return h.hexdigest()[:16]
def verifier(d, R):
    f = os.path.join(d, 'empreinte.txt'); v = open(f).read().strip() if os.path.exists(f) else ''
    if v != empreinte(R): raise RuntimeError('L ARME A CHANGE depuis l allegement : refaire alleger, deplier, texturer')
def charger_arme(R):
    sys.path.insert(0, os.path.join(RACINE, R.ARME)); import arme; [importlib.import_module(m) for m in getattr(R, 'MODULES', ())]; return arme
def construire(arme, fonctions, graine):
    """Meme suite que le bloc principal de l'arme. fonctions : 'p54B+finir'."""
    arme.list = ordonner; random.seed(graine); arme.vide()
    for f in fonctions.split('+'):          # 'harpon', ou 'monobloc.construire:oA' quand le modele est dans un autre fichier
        n, _, v = f.partition(':'); m, _, n = n.rpartition('.'); g = getattr(importlib.import_module(m) if m else arme, n); g(v) if v else g()
    bpy.context.view_layer.update()
def ordonner(*a):
    """list() pour l'arme : un ensemble d'objets sort toujours dans l'ordre de creation, sinon les numeros changent a chaque lancement."""
    if a and isinstance(a[0], (set, frozenset)) and all(isinstance(o, bpy.types.Object) for o in a[0]): r = {o: i for i, o in enumerate(bpy.context.scene.objects)}; return sorted(a[0], key=lambda o: r.get(o, 0))
    return list(*a)
def visibles():
    return [o for o in bpy.context.scene.objects if o.type in ('MESH','CURVE','FONT') and not o.hide_render]

def rdp(P, eps):
    if len(P) < 3: return list(P)
    a, b = Vector(P[0]), Vector(P[-1]); d = b-a; L = d.length; m, k = 0, 0
    for i in range(1, len(P)-1):
        v = Vector(P[i])-a; e = (v-d*(max(0,min(1,v.dot(d)/(L*L))))).length if L > 1e-9 else v.length
        if e > m: m, k = e, i
    return rdp(P[:k+1], eps)[:-1]+rdp(P[k:], eps) if m > eps else [P[0], P[-1]]
def rdp_ferme(P, eps):
    k = max(range(len(P)), key=lambda i: (Vector(P[i])-Vector(P[0])).length); return rdp(P[:k+1], eps)[:-1]+rdp(P[k:]+[P[0]], eps)[:-1]
def cotes(r, n):
    if n <= 8: return n
    return min(n, 8 if r < .05 else 10 if r < .09 else 12 if r < .16 else 18 if r < .24 else 24 if r < .30 else 36 if r < .70 else 60)      # grands disques : contour visible de pres

def simplifier(arme):
    """Remplace les formes de base dans tous les modules charges par l'arme."""
    import atelier as A; mods = [m for m in sys.modules.values() if getattr(m, '__file__', None) and os.path.abspath(m.__file__).startswith(os.path.join(RACINE, 'armes'))]
    vieux = {k: getattr(A, k) for k in ('lier','tour','profil','boite','cable')}
    def lier(me, nom, mat, bev=0., seg=3, angle=30):
        o = vieux['lier'](me, nom, mat, 0 if bev <= .012 else bev, 3 if bev >= .08 else 1, angle); me.set_sharp_from_angle(angle=math.radians(50)); return o
    def tour(prof, mat, pos=(0,0,0), axe='X', n=48, nom='tour', bev=0, ferme=False):
        r = max(p[1] for p in prof)
        if nom == 'isolateur': return vieux['tour'](rdp(list(prof), .06*r), mat, pos, axe, 16, nom, bev, ferme)
        if nom == 'ondule' and mat == arme.M.get('CUIVRE'): return vieux['tour'](rdp(list(prof), .10*r), mat, pos, axe, 10, nom, bev, ferme)      # bobine de cuivre, pas un filet
        if nom == 'ondule' and r < .08: m = (r+min(p[1] for p in prof))/2; prof = [(prof[0][0], m), (prof[-1][0], m)]      # filet de boulon : dans le relief
        eps = max(.003, .010*r); q = rdp_ferme(list(prof), eps) if ferme else rdp(list(prof), eps)
        return vieux['tour'](q, mat, pos, axe, 6 if nom == 'glacon' else cotes(r, n), nom, bev, ferme)
    def profil(pts, larg, mat, nom='profil', y=0, bev=.03, seg=3): return vieux['profil'](rdp_ferme(list(pts), .006), larg, mat, nom, y, bev, seg)
    def boite(c, t, mat, bev=.02, rot=(0,0,0), nom='boite'): return vieux['boite'](c, t, mat, bev if min(t) >= .10 else 0, rot, nom)
    def cable(pts, r, mat, rayons=None, nom='cable', cyc=False, res=16):
        o = vieux['cable'](pts, r, mat, rayons, nom, cyc, 1 if nom in ('tete de bobine','laniere serree','filet laiton') or nom == 'ressort' and r < .025 else 2 if res <= 4 or len(pts) > 10 or nom in ('lien','vapeur') else 3 if nom == 'bras de verre' else 5); o.data.bevel_resolution = 2 if nom == 'tuyau' or r >= .035 else 1; return o
    def tore(R, r, mat, pos, rot=(0,0,0), nom='anneau'):
        k = 5 if r < .02 else 7; T = [(r*1.06*math.cos(a), R+r*1.06*math.sin(a)) for a in [2*math.pi*j/k+math.pi/2 for j in range(k)]]
        if any(mat == arme.M.get(q) for q in ('FIL','CUIVRE')) and R > .25 and r < .06: T = [(-r, R-.35*r), (-.58*r, R+.86*r), (.58*r, R+.86*r), (r, R-.35*r)]      # spire de bobine : seul le dehors se voit
        o = vieux['tour'](T, mat, pos, ferme=True, n=cotes(R, 72), nom=nom); o.rotation_euler = rot; return o
    def sphere(r, pos, mat, ech=(1,1,1), nom='sphere'):
        bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=4 if r < .012 else 8 if r < .04 else 12 if r < .06 else 18, v_segments=3 if r < .012 else 5 if r < .04 else 7 if r < .06 else 10, radius=r); bmesh.ops.scale(bm, vec=ech, verts=bm.verts); o = A.depuis_bm(bm, nom, mat); o.location = pos; return o
    def cordage(pts, r, pas=5.2):            # un seul cable lisse ; les torons vivent dans la carte de relief
        P = [Vector(p) for p in pts]; S = [0]
        for a, b in zip(P, P[1:]): S.append(S[-1]+(b-a).length)
        q = [P[0]]; c = 0
        for i in range(1, len(P)-1):
            if S[i]-c >= .058: q.append(P[i]); c = S[i]
        o = vieux['cable']([tuple(p) for p in q+[P[-1]]], r*1.02, arme.M['CORDE'], None, 'toron', False, 1); o.data.bevel_resolution = 1
        for k in range(2): bm = bmesh.new(); bmesh.ops.create_cube(bm, size=.001); A.depuis_bm(bm, 'toron vide', None)
        return o
    def ligature(x, r, y=0, z=0, n=6, ep=.011, mat='ACIER', pas=2.0):      # une bague ; les fils sont dans le relief. Meme nombre de tirages au sort que l'original.
        for k in range(n): random.uniform(-.03,.03)
        e = r+ep*1.55; vieux['tour']([(x-ep,r-.01),(x-ep*.7,e),(x+(n-1)*ep*pas+ep*.7,e),(x+(n-1)*ep*pas+ep,r-.01)], arme.M[mat], (0,y,z), 'X', cotes(e, 72), 'ligature')
        for k in range(n-1): bm = bmesh.new(); bmesh.ops.create_cube(bm, size=.001); A.depuis_bm(bm, 'toron vide', None)
        cable([(x+n*ep*pas*.5,y-r-ep,z),(x+n*ep*pas*.5+.03,y-r-.05,z+.02),(x+n*ep*pas*.5+.02,y-r-.08,z-.02)], ep*.9, arme.M[mat], nom='torsade')
    if 'crocs' in sys.modules:
        f0 = sys.modules['crocs'].forge
        def forge(pts, larg, haut, mat, nom='croc forge', vrille=None, n=26, ch=.42): return f0(pts, larg, haut, mat, nom, vrille, 12 if vrille else 7, ch)
    else: forge = None
    def soudure(pts, r=.026, mat='SOUDURE'):      # un cordon lisse ; memes tirages au sort que l'original
        P = [Vector(p) for p in pts]
        for a, b in zip(P, P[1:]):
            for k in range(max(2, int((b-a).length/(r*.62)))): [random.uniform(-1,1) for _ in range(4)]
        o = vieux['cable'](pts, r*1.02, arme.M[mat], None, 'soudure', False, 1); o.data.bevel_resolution = 1; return o
    autres = {}
    def garder(module, nom, faire):
        if module in sys.modules and hasattr(sys.modules[module], nom): autres[nom] = faire(getattr(sys.modules[module], nom))
    garder('gyro', 'bras', lambda f0: lambda pts, mat, y=0, rx=0, ch=.32, n=9, nom='bras', bev=.012: f0(pts, mat, y, rx, ch, max(2, min(n, 12//len(pts)+1)), nom, bev))
    garder('coeurs', 'accretion', lambda f0: lambda c, r, rot=(.36,.22,0), NA=360, NR=44, f=6, nom='accretion': f0(c, r, rot, 32 if r > .1 else 14, 4, f, nom))
    garder('interieurs', 'courant', lambda f0: lambda x0, x1, Rf, vis_, force, g=0, dens=1., NX=170, NA=150, *k, **q: f0(x0, x1, Rf, vis_, force, g, dens, 12, 14, *k, **q))
    def balaye_(f0):      # barre : on ne garde que les points ou la courbe tourne
        def balaye(P, N, H, W, mat, nom='ruban'):
            q = [tuple(p) for p in rdp(P, .008)]; K = [i for i, p in enumerate(P) if tuple(p) in q]
            return f0([P[i] for i in K], [N[i] for i in K], [H[i] for i in K], [W[i] for i in K], mat, nom)
        return balaye
    garder('liaisons', 'balaye', balaye_)
    garder('monobloc', 'fondre', lambda f0: lambda v, c, mat, voxel=.0135, it=30, avant=16: f0(v, c, mat, max(voxel, .0135), max(8, int(it*(voxel/max(voxel, .0135))**2)), avant))      # meme arrondi, moins de points
    garder('monobloc', 'secteur', lambda f0: lambda ext, ep, a, larg, mat, n=7, nom='volet': f0(ext, ep, a, larg, mat, 4, nom))
    neuf = dict(autres, ligature=ligature, soudure=soudure, lier=lier, tour=tour, profil=profil, boite=boite, cable=cable, tore=tore, sphere=sphere, cordage=cordage)
    if forge: neuf['forge'] = forge
    for m in mods:
        for k, f in neuf.items():
            if hasattr(m, k): setattr(m, k, f)
    return vieux

def boulon_simple(o):
    """Garde la tete du boulon : enveloppe des points plus larges que la tige."""
    P = [v.co.copy() for v in o.data.vertices]; R = max(math.hypot(p.x, p.y) for p in P); T = [p for p in P if math.hypot(p.x, p.y) > R*.66]; z0, z1 = min(p.z for p in T), max(p.z for p in P if p.z >= min(q.z for q in T)); T += [p for p in P if p.z >= z0]
    bm = bmesh.new(); [bm.verts.new(p) for p in T]; r = bmesh.ops.convex_hull(bm, input=bm.verts); bmesh.ops.delete(bm, geom=list({g for g in r['geom_interior']+r['geom_unused'] if isinstance(g, bmesh.types.BMVert)}), context='VERTS')
    bmesh.ops.dissolve_limit(bm, angle_limit=math.radians(12), verts=bm.verts, edges=bm.edges); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('boulon'); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=math.radians(35)); return me
def decimer(o, cible):
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()); q = e.to_mesh(); q.calc_loop_triangles(); n = max(1, len(q.loop_triangles)); e.to_mesh_clear(); m = o.modifiers.new('d', 'DECIMATE'); m.ratio = min(1, cible/n)

def figer(o, ouvert=False):
    """Maillage simple, modificateurs et position appliques."""
    dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg), preserve_all_data_layers=True, depsgraph=dg); me.transform(o.matrix_world); me.materials.clear()
    if o.matrix_world.determinant() < 0: me.flip_normals()
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-6); b = [e for e in bm.edges if e.is_boundary]
    if b and not ouvert: bmesh.ops.holes_fill(bm, edges=b, sides=0); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bm.to_mesh(me)      # Roblox veut des formes fermees
    bm.free(); return me
def poser_copies(me, copies):
    """UV d'une piece copiee = celles de son modele, sommet par sommet. Une copie en miroir parcourt ses faces a l'envers : recopier dans l'ordre tordrait l'image."""
    num = [x.value for x in me.attributes['num'].data]; V = {}; U = me.uv_layers[0].data; secours = 0
    for p in me.polygons: V.setdefault(num[p.index], set()).update(p.vertices)
    rang = {n: {v: k for k, v in enumerate(sorted(s))} for n, s in V.items()}
    neuf = {}
    for i, j in copies.items():
        p, q = me.polygons[i], me.polygons[j]; r = {rang[num[j]][me.loops[k].vertex_index]: k for k in q.loop_indices}; P = [rang[num[i]][me.loops[k].vertex_index] for k in p.loop_indices]
        if set(P) == set(r): S = [r[x] for x in P]
        else: S = list(q.loop_indices); secours += 1
        for a, b in zip(p.loop_indices, S): neuf[a] = U[b].uv.copy()
    for a, w in neuf.items(): U[a].uv = w
    return secours
def moities(i, me, p, nom, mt):
    """Forme symetrique : on garde la moitie droite (-Y) et on la retourne. Les deux partagent la meme image, deux fois plus nette. Soudees a l'assemblage."""
    from mathutils import Matrix
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], dist=1e-5, plane_co=(0,0,0), plane_no=(0,1,0), clear_outer=True)
    for e in [e for e in bm.edges if e.is_boundary]:
        for v in e.verts: v.co.y = 0
    bm.to_mesh(me); bm.free(); g = me.copy(); g.transform(Matrix.Scale(-1, 4, (0,1,0))); g.flip_normals(); return [(i, me, p, nom, mt), (i+1000, g, p, nom, mt)]
def tri(me): me.calc_loop_triangles(); return len(me.loop_triangles)

if __name__ == '__main__':
    d = os.path.abspath(sys.argv[sys.argv.index('--')+1]); R = charger_recette(d); arme = charger_arme(R); vx = simplifier(arme); hasattr(R, 'formes') and R.formes(arme, vx); construire(arme, R.FONCTION, R.GRAINE)
    L = visibles(); assert len(L) == R.NOMBRE, 'l arme a change : %d morceaux au lieu de %d' % (len(L), R.NOMBRE); tot = {}; atl = {}; garde = []; effets = {o for o in bpy.data.objects if o.type == 'LIGHT'}
    for i, o in enumerate(L):
        p = R.piece(i)
        if p is None: effets.add(o); continue
        if p == '': continue
        mat = o.material_slots[0].material.name if o.material_slots and o.material_slots[0].material else ''
        if i not in getattr(R, 'GARDER', ()) and (o.type == 'FONT' or mat in R.CUITS or o.name.startswith('toron vide') or i in getattr(R, 'CUITS_NUM', ())): continue
        if o.name.startswith('Bolt'): o.data = boulon_simple(o)
        for n, c in R.DECIMER.items():
            if o.name.split('.')[0] == n: decimer(o, c)
        garde.append((i, o, p, mat))
    if len(effets): bpy.data.libraries.write(os.path.join(d, 'effets.blend'), effets)      # arcs et lampes : pas dans le modele, refaits en effets dans Roblox
    bpy.context.view_layer.update(); F = [(i, figer(o, R.PIECES[p].get('ouvert')), p, o.name, m) for i, o, p, m in garde]
    for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
    F = [y for x in F for y in (moities(*x) if x[0] in getattr(R, 'MIROIR', ()) else [x])]
    P = list(R.PIECES); par = {}; EMP = {}
    for i, me, p, nom, mt in F:
        if R.PIECES[p].get('interieur'): me.flip_normals()      # paroi vue par l'interieur
        n = tri(me); tot[p] = tot.get(p, 0)+n; par[nom.split('.')[0]] = par.get(nom.split('.')[0], 0)+n
        for nom_a, v in (('piece', P.index(p)), ('classe', R.classe(i, nom)), ('num', i), ('groupe', EMP.setdefault((nom.split('.')[0], mt, R.famille(i) if hasattr(R, 'famille') else 0), len(EMP)+1) if nom.split('.')[0] in getattr(R, 'EMPILER', ()) else 0)): me.attributes.new(nom_a, 'INT', 'FACE').data.foreach_set('value', [v]*len(me.polygons))
        o = bpy.data.objects.new('m%03d' % i, me); bpy.context.scene.collection.objects.link(o); atl.setdefault(R.PIECES[p]['atlas'], []).append(o)
    for a, O in atl.items():
        for x in bpy.context.selected_objects: x.select_set(False)
        for o in O: o.select_set(True)
        bpy.context.view_layer.objects.active = O[0]; bpy.ops.object.join() if len(O) > 1 else None; o = bpy.context.view_layer.objects.active; o.name = 'atlas_'+a
        if len(o.data.uv_layers) == 0: o.data.uv_layers.new(name='UVMap')
        while len(o.data.uv_layers) > 1: o.data.uv_layers.remove(o.data.uv_layers[-1])
    for p in P: print('CTRL %-18s %6d' % (p, tot.get(p, 0)))
    print('CTRL', '  '.join('%s %d' % x for x in sorted(par.items(), key=lambda x: -x[1])[:22])); print('CTRL TOTAL %d triangles, %d pieces' % (sum(tot.values()), len(P))); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(d, 'leger.blend')); open(os.path.join(d, 'empreinte.txt'), 'w').write(empreinte(R))
