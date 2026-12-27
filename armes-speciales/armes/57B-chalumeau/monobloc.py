# 57B, base reacteur "monobloc" : metal gris lisse, poignees et gachette prises dans la coque. Vues mA, mB, mC, mD (+ suffixe 2 : trois quarts avant).
from reacteur import *
from reacteur import _ecrit, _face

# ---------- un seul bloc, bords fondus ----------
def _joindre(objs, nom):
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new()
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); bm.from_mesh(me)
    for o in objs: bpy.data.objects.remove(o)
    for f in bm.faces: f.material_index = 0
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free(); o = bpy.data.objects.new(nom, me); bpy.context.scene.collection.objects.link(o); return o
def _appliquer(o):
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
def _remailler(o, v): m = o.modifiers.new('r','REMESH'); m.mode = 'VOXEL'; m.voxel_size = v; m.use_smooth_shade = True
def _lisser(o, it): m = o.modifiers.new('s','SMOOTH'); m.factor = .5; m.iterations = it
def fondre(volumes, coupes, mat, voxel=.0135, it=30, avant=16):
    """Union des volumes adoucie, puis creusee, puis adoucie encore : tout a l'air coule d'une piece."""
    o = _joindre(volumes, 'monobloc'); _remailler(o, .028); _lisser(o, avant); _appliquer(o)
    c = _joindre(coupes, 'coupes'); m = o.modifiers.new('d','BOOLEAN'); m.operation = 'DIFFERENCE'; m.solver = 'EXACT'; m.use_self = True; m.object = c; _appliquer(o); bpy.data.objects.remove(c)
    B = Matrix.Rotation(.61, 4, 'X') @ Matrix.Rotation(.47, 4, 'Y') @ Matrix.Rotation(.83, 4, 'Z'); o.data.transform(B)      # grille de biais : les bords droits ne font plus d'escalier
    _remailler(o, voxel); _lisser(o, it); _appliquer(o); o.data.transform(B.inverted()); o.data.materials.clear(); o.data.materials.append(M[mat])
    for p in o.data.polygons: p.use_smooth = True; p.material_index = 0
    print('monobloc', len(o.data.vertices), flush=True); return o
def toucher(o, x, z, y0=-3, d=(0,1,0)):
    ok, p, n, _ = o.ray_cast(Vector((x,y0,z)), Vector(d)); return (p, n) if ok else (Vector((x,-.5,z)), Vector((0,-1,0)))
def oblong(x0, x1, z0, z1, l=3, y=0, r=None):
    """Trou aux bouts ronds, traversant par defaut."""
    r = r or min(x1-x0, z1-z0)/2*.98; P = []
    for cx, cz, a0 in ((x1-r,z1-r,0),(x0+r,z1-r,pi/2),(x0+r,z0+r,pi),(x1-r,z0+r,3*pi/2)): P += [(cx+r*math.cos(a0+k*pi/16), cz+r*math.sin(a0+k*pi/16)) for k in range(9)]
    return profil(P, l, M['GRIS'], 'trou', y=y, bev=0)
def forme(pts, l=3, y=0): return profil(lisse(pts, 8), l, M['GRIS'], 'trou', y=y, bev=0)
def quille(pts, l=.46): return profil(lisse(pts, 8), l, M['GRIS'], 'quille', bev=.12, seg=5)
def logement(x0, x1, r, y, z): return tour([(x0-.10,.05),(x0-.08,r*.7),(x0,r+.035),(x1,r+.035),(x1+.08,r*.7),(x1+.10,.05)], M['GRIS'], (0,y,z), n=48, nom='logement')
def capsule(x0, x1, r, y, z, mat='GRIS2', txt=None):
    p = [(x0+r-r*math.cos(a), max(.004, r*math.sin(a))) for a in [k*pi/24 for k in range(13)]]+[(x1-r+r*math.sin(a), max(.004, r*math.cos(a))) for a in [k*pi/24 for k in range(13)]]
    tour(p, M[mat], (0,y,z), n=64, nom='capsule')
    for x in (x0+r*1.25, x1-r*1.25): tour([(-.012,r+.001),(-.010,r+.007),(.010,r+.007),(.012,r+.001)], M['GRIS3'], (x,y,z), n=64, nom='jonc')
    if txt: _ecrit(txt, ((x0+x1)/2, y-r+.004, z), r*.95, M['ENCRE'], prof=.012)
def detente(x, z):
    x += .15; z -= .02; cable([(x-.02,0,z+.10),(x+.05,0,z-.06),(x+.03,0,z-.20),(x-.05,0,z-.30)], .055, M['GRIS3'], [1.3,1.15,1,.75], 'detente')
def coeur(x, z, R, prof=1.0, n=22):
    """Interieur de la bouche : paroi chaude, aubes, bulbe lisse, dard bleu central. x = levre."""
    tour([(-prof,.02),(-prof,R*.99)], M['COEUR'], (x,0,z), n=64, nom='fond'); tube(x-prof, x-.24, R*1.02, .02, M['PAROI'], 0, z)
    for k in range(n): o = boite((0,0,0), (.12,.016,R*.56), M['GRIS3'], .005, nom='aube'); o.matrix_world = Matrix.Translation((x-prof*.55,0,z)) @ Matrix.Rotation(2*pi*k/n, 4, 'X') @ Matrix.Translation((0,0,R*.70)) @ Matrix.Rotation(.5, 4, 'Z')
    tour(courbe([(-prof*.75,R*.40),(-prof*.45,R*.47),(-prof*.22,R*.30),(-.10,.05),(-.07,.006)]), M['GRIS2'], (x,0,z), n=56, nom='bulbe'); tour([(-prof*.50,R*.475),(-prof*.44,R*.475)], M['COEUR'], (x,0,z), n=56)
def compteur(o, x, z, r=.17):
    p, n = toucher(o, x, z); manometre(x, p.y+.085, z, r, 2.4); return p
def vis_plates(o, pts, r=.034):
    for x, z in pts: p, n = toucher(o, x, z); oriente(tour([(-.02,r),(.002,r),(.004,r*.9)], M['GRIS3'], p, n=24, nom='vis'), n); q = boite(p+n*.004, (.006,r*1.5,.009), M['VIDE'], 0, nom='fente'); q.rotation_mode = 'QUATERNION'; q.rotation_quaternion = n.to_track_quat('X','Z')
def gris(nom, col, rug=.30, joints=()):
    """Metal gris satine, uni : a peine quelques nuances, creux assombris, joints de tole dessines dans la matiere."""
    g = G(nom); n = g.bruit(1.1, 3, .5); c = g.mel(g.rampe(n, .35, .65), col, x_(col,.96)); c = g.mel(g.op('MULTIPLY', g.rampe(g.creux(.20), .20, .85), .75), c, x_(col,.10)); c = g.mel(g.op('MULTIPLY', g.rampe(g.aretes(.03), .02, .14), .45), c, x_(col,1.5)); h = None
    for x in joints:
        m = g.n('ShaderNodeMath', operation='SUBTRACT'); g.l(axe(g,0), m.inputs[0]); m.inputs[1].default_value = x; q = g.n('ShaderNodeMath', operation='ABSOLUTE'); g.l(m.outputs[0], q.inputs[0])
        t = g.rampe(q.outputs[0], .006, .012, 1, 0); c = g.mel(t, c, (.012,.012,.013)); h = t if h is None else g.op('MAXIMUM', h, t)
    if joints and FLANC[0] == 'D': t = trait_panneau(g); c = g.mel(t, c, (.012,.012,.013)); h = g.op('MAXIMUM', h, t)
    g.l(c, g.p.inputs['Base Color']); g.p.inputs['Metallic'].default_value = 1; g.l(g.rampe(g.bruit(6,3), .3, .7, rug-.03, rug+.04), g.p.inputs['Roughness'])
    if h is not None: g.relief(g.op('SUBTRACT', 1., h), .5, .012)
    return g.m
def x_(c, k): return tuple(min(1, v*k) for v in c)

# ---------- A : le galet (court, tres rond) ----------
def mA():
    c = Coque([(.30,.22,.34,.42),(.9,.24,.56,.62),(2.2,.27,.84,.86),(3.6,.27,.93,.93),(4.8,.27,.84,.84),(5.6,.27,.66,.66)], 'GRIS')
    q = quille([(.70,.30),(.56,-.24),(.95,-.78),(1.60,-1.16),(2.25,-1.20),(2.85,-1.05),(3.5,-1.12),(4.10,-1.05),(4.55,-.62),(4.9,-.1),(4.0,.3)], .52)
    o = fondre([c.o, q], [forme([(.92,-.12),(1.34,-.14),(1.42,-.42),(1.30,-.72),(1.02,-.52),(.84,-.30)]), forme([(1.98,-.38),(2.72,-.44),(2.84,-.68),(2.66,-.88),(2.02,-.88),(1.86,-.66)]), forme([(3.36,-.56),(3.86,-.56),(4.06,-.70),(3.84,-.92),(3.42,-.94),(3.26,-.76)]),
        tour([(-.55,.49),(.30,.49),(.36,.62)], M['GRIS'], (5.32,0,.27), n=72), tour([(-.62,.49),(.05,.49)], M['GRIS'], (5.4,0,.27), n=72), tour([(-.36,.45),(1,.45)], M['GRIS'], (3.35,-.62,.32), 'Y', n=72), oblong(1.38,2.66,.40,.80,.60,-.80), oblong(4.08,5.06,.42,.80,.60,-.84)], 'GRIS')
    coeur(5.62, .27, .50, .85); capsule(1.46,2.58,.155,-.58,.60,txt='57'); capsule(4.16,4.98,.145,-.62,.61); detente(2.06,-.42)
    def turbine():
        tour([(0,.44),(.02,.44)], M['COEUR'], n=64); tour([(.0,.44),(.36,.44),(.38,.42),(.38,.40),(.0,.40)], M['GRIS3'], ferme=True, n=72)
        for k in range(20): b = boite((0,0,0), (.018,.12,.30), M['GRIS2'], .005, nom='aube'); b.matrix_world = Matrix.Translation((.17,0,0)) @ Matrix.Rotation(2*pi*k/20, 4, 'X') @ Matrix.Translation((0,0,.25)) @ Matrix.Rotation(.8, 4, 'Z')
        tour(courbe([(.02,.13),(.18,.13),(.28,.09),(.34,.004)]), M['GRIS2'], n=40)
    deplacer(turbine, Matrix.Translation((3.35,-.42,.32)) @ Matrix.Rotation(-pi/2, 4, 'Z')); compteur(o, 1.02, .36, .15); vis_plates(o, [(2.75,.82),(3.95,.82),(2.72,-.14),(4.6,-.02)])

# ---------- B : le barillet fondu ----------
def mB():
    c = Coque([(.15,.24,.28,.38),(.8,.25,.44,.50),(1.9,.27,.68,.72),(2.7,.28,.90,.90),(4.6,.28,.90,.90),(5.3,.28,.74,.74),(5.95,.28,.60,.60)], 'GRIS')
    q = quille([(.55,.30),(.40,-.20),(.75,-.74),(1.35,-1.16),(2.05,-1.22),(2.75,-1.10),(3.45,-1.20),(4.10,-1.10),(4.5,-.72),(4.7,-.2),(3.8,.3)], .50)
    A = [pi+k*.56 for k in (1,0,-1,-2,-3,-4,-5)]; R = .80; P_ = lambda a, r=R: (r*math.cos(a), .28+r*math.sin(a)); A = [pi+.50-.0]+[pi-.12-k*.62 for k in range(6)]
    o = fondre([c.o, q], [forme([(.72,-.10),(1.10,-.12),(1.20,-.42),(1.08,-.70),(.80,-.50),(.62,-.28)]), forme([(1.78,-.46),(2.44,-.58),(2.62,-.74),(2.46,-.93),(1.82,-.93),(1.64,-.68)]), forme([(3.24,-.72),(3.76,-.72),(3.96,-.82),(3.76,-.98),(3.30,-.98),(3.12,-.85)]),
        tour([(-.75,.46),(.20,.46),(.26,.58)], M['GRIS'], (5.78,0,.28), n=72)]+[logement(2.62,4.66,.195,*P_(a)) for a in A[1:]]+[logement(2.62,4.66,.13,-.74,-.22)], 'GRIS')
    for k, a in enumerate(A[1:]):
        y, z = P_(a); capsule(2.62,4.66,.195,y,z,txt='57' if k == 0 else None); v = Vector((0,math.cos(a),math.sin(a))); oriente(tour([(-.03,.060),(-.03,.082),(.012,.082),(.018,.060)], M['GRIS3'], Vector((4.05,y,z))+v*.19, ferme=True, n=32), v); oriente(tour([(-.02,.062),(.006,.062)], M['COEUR'], Vector((4.05,y,z))+v*.19, n=28, nom='hublot'), v)
    capsule(2.62,4.66,.13,-.72,-.22); coeur(6.0, .28, .47, .95); detente(1.86,-.50); compteur(o, 1.62, .34, .15)
    for k in range(3): tore(.60-.012*k, .014, M['GRIS3'], (5.62+.09*k,0,.28))

# ---------- C : la torpille (longue, tout en une ligne) ----------
def mC():
    c = Coque([(.12,.26,.26,.40),(.7,.28,.40,.50),(1.8,.32,.56,.60),(3.6,.34,.64,.64),(5.2,.34,.62,.62),(6.2,.34,.56,.56),(6.9,.34,.50,.50)], 'GRIS')
    q = quille([(.50,.40),(.34,-.14),(.60,-.62),(1.22,-1.02),(1.85,-1.10),(2.6,-.92),(3.6,-.86),(4.4,-.84),(5.0,-.62),(5.6,-.20),(4.6,.4)], .44)
    ou = [oblong(4.94+k*.25,5.07+k*.25,-.04,.72,.5,-.62) for k in range(4)]
    o = fondre([c.o, q], [forme([(.62,-.02),(1.00,-.04),(1.08,-.34),(.96,-.60),(.70,-.42),(.52,-.20)]), forme([(1.62,-.30),(2.34,-.40),(2.50,-.54),(2.34,-.74),(1.70,-.80),(1.50,-.54)]), oblong(3.05,4.30,-.66,-.40), logement(2.05,4.45,.18,-.50,.42), tour([(-.9,.40),(.20,.40),(.26,.50)], M['GRIS'], (6.74,0,.34), n=72)]+ou, 'GRIS')
    tour([(4.75,.47),(6.05,.47)], M['COEUR'], (0,0,.34), n=64, nom='foyer'); capsule(2.05,3.22,.18,-.48,.42,txt='57'); capsule(3.28,4.45,.18,-.48,.42); coeur(6.96, .34, .41, .80); detente(1.70,-.34); compteur(o, 1.50, .40, .15); vis_plates(o, [(4.68,.62),(4.68,.06),(6.2,.62),(6.2,.06)], .028)

# ---------- D : la turbine a nu ----------
def mD():
    c = Coque([(.15,.24,.28,.40),(.8,.26,.46,.54),(1.8,.29,.70,.74),(2.8,.30,.84,.84),(4.6,.30,.84,.84),(5.6,.30,.70,.70),(6.3,.30,.58,.58)], 'GRIS')
    q = quille([(.55,.32),(.40,-.20),(.72,-.72),(1.32,-1.12),(1.98,-1.18),(2.7,-1.05),(3.6,-1.10),(4.35,-1.02),(4.85,-.66),(5.2,-.1),(4.2,.3)], .50)
    o = fondre([c.o, q], [forme([(.70,-.08),(1.08,-.10),(1.17,-.40),(1.05,-.67),(.78,-.48),(.60,-.26)]), forme([(1.74,-.42),(2.40,-.52),(2.58,-.68),(2.42,-.88),(1.80,-.90),(1.61,-.64)]), oblong(3.25,4.30,-.92,-.66), oblong(2.12,5.10,-.08,.74, 1.5, -.75, .30), logement(2.5,4.6,.16,-.18,1.04), tour([(-.85,.47),(.20,.47),(.26,.58)], M['GRIS'], (6.12,0,.30), n=72)], 'GRIS')
    tour([(2.0,.13),(5.2,.13)], M['GRIS3'], (0,0,.30), nom='arbre'); capsule(2.5,4.6,.16,-.18,1.03,txt=None)
    for k in range(6):
        x = 2.36+k*.19; r = .70-.02*k; tour([(-.045,.36),(.045,.36)], M['GRIS2' if k%2 else 'GRIS3'], (x,0,.30), n=64)
        for j in range(28): b = boite((0,0,0), (.014,.08,r-.32), M['GRIS2'], .004, nom='aube'); b.matrix_world = Matrix.Translation((x,0,.30)) @ Matrix.Rotation(2*pi*j/28, 4, 'X') @ Matrix.Translation((0,0,.32+(r-.32)/2)) @ Matrix.Rotation(.6, 4, 'Z')
    for a in (pi-.66, pi, pi+.66):
        y, z = .47*math.cos(a), .30+.47*math.sin(a); tour([(3.62,.12),(4.42,.12)], M['COEUR'], (0,y,z), n=40, nom='feu'); ecran(3.56, 4.46, .165, 'GRIS2', 7, 5, .016, y, z); tour([(3.40,.06),(3.48,.14),(3.58,.172)], M['GRIS2'], (0,y,z), n=40)
    for k in range(2):
        x = 4.66+k*.20; tour([(-.05,.38),(.05,.38)], M['GRIS3'], (x,0,.30), n=64)
        for j in range(30): b = boite((0,0,0), (.016,.085,.32), M['PAROI'], .004, nom='ailette'); b.matrix_world = Matrix.Translation((x,0,.30)) @ Matrix.Rotation(2*pi*j/30, 4, 'X') @ Matrix.Translation((0,0,.52)) @ Matrix.Rotation(-.6, 4, 'Z')
    coeur(6.34, .30, .48, .90); detente(1.82,-.46); compteur(o, 1.52, .36, .15); vis_plates(o, [(2.02,.84),(5.22,.80),(5.22,-.10),(2.02,-.06)])

# ---------- E : melange A + C (galet, ouies de feu juste avant la bouche), identique des deux cotes ----------
def turbine_flanc(n=22):
    tour([(-.02,.44),(.0,.44)], M['FOYER'], n=64); tour([(.0,.45),(.36,.45),(.39,.43),(.39,.40),(.0,.40)], M['GRIS3'], ferme=True, n=72)
    for k in range(n): b = boite((0,0,0), (.018,.12,.30), M['GRIS2'], .005, nom='aube'); b.matrix_world = Matrix.Translation((.17,0,0)) @ Matrix.Rotation(2*pi*k/n, 4, 'X') @ Matrix.Translation((0,0,.25)) @ Matrix.Rotation(.8, 4, 'Z')
    tour(courbe([(.02,.13),(.18,.13),(.28,.09),(.34,.004)]), M['GRIS2'], n=40)
Z = .27
# ---------- piece du flanc : remplacants du ventilateur (FLANC[0] = '' ancien ventilateur, sinon A, B, C, D) ----------
FLANC = ['']; PANNEAU = (2.95, 3.97, .0, .66, .13)
def _m(g, op, a, b=None):
    """Calcul sans bornes (g.op coupe entre 0 et 1)."""
    n = g.n('ShaderNodeMath', operation=op)
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): n.inputs[i].default_value = v
        else: g.l(v, n.inputs[i])
    return n.outputs[0]
def trait_panneau(g):
    """Joint fin d'une trappe aux coins ronds, dessine dans la matiere."""
    x0, x1, z0, z1, r = PANNEAU; q = [_m(g, 'ADD', _m(g, 'ABSOLUTE', _m(g, 'SUBTRACT', axe(g,i), (a+b)/2)), r-(b-a)/2) for i, a, b in ((0,x0,x1),(2,z0,z1))]; p = [_m(g, 'MAXIMUM', v, 0.) for v in q]
    d = _m(g, 'ADD', _m(g, 'SQRT', _m(g, 'ADD', _m(g, 'MULTIPLY', p[0], p[0]), _m(g, 'MULTIPLY', p[1], p[1]))), _m(g, 'MINIMUM', _m(g, 'MAXIMUM', q[0], q[1]), 0.)); return g.rampe(_m(g, 'ABSOLUTE', _m(g, 'SUBTRACT', d, r)), .006, .012, 1, 0)
def percer(s):
    f = FLANC[0]
    if f == 'B': return [oblong(2.93,3.97,-.02,.66,1.0,s*.80,.13)]
    if f == 'D': return [oblong(3.26,3.66,.27,.39,.24,s*.93)]
    return [tour([(-.36,.455),(1,.455)] if s < 0 else [(-1,.455),(.36,.455)], M['GRIS'], (3.35,s*.62,.32), 'Y', n=72)]
def aubage(x, n, r0, r1, corde, a0, a1, mat, cambre=.12, ep=.007):
    """Vraies pales : fines, bombees, vrillees du pied vers la pointe."""
    bm = bmesh.new(); K = 9; S = 7
    for k in range(n):
        an = []; w = 2*pi*k/n
        for i in range(S):
            t = i/(S-1); r = r0+(r1-r0)*t; st = a0+(a1-a0)*t; c = corde*(1+.15*t); V = []
            for cote in (1, -1):
                for j in (range(K) if cote == 1 else range(K-2, 0, -1)):
                    u = j/(K-1)-.5; h = cambre*c*(1-4*u*u)+cote*ep*max(0, 1-4*u*u)**.5; a = u*c; V.append(Vector((a*math.cos(st)-h*math.sin(st), a*math.sin(st)+h*math.cos(st), r)))
            an.append([bm.verts.new(Matrix.Rotation(w, 3, 'X') @ v + Vector((x,0,0))) for v in V])
        N = len(an[0])
        for a, b in zip(an, an[1:]):
            for j in range(N): bm.faces.new((a[j], a[(j+1)%N], b[(j+1)%N], b[j])).smooth = True
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = depuis_bm(bm, 'aubage', mat, 0)
    for f in o.data.polygons: f.use_smooth = True
    return o
def _fond(x, r): tour([(x-.02,r),(x,r)], simple('fond sombre', (.02,.018,.017), .6, 0, (1,.17,.01), .30), n=64, nom='fond')
def _ronde(n, r, x, ray, mat='GRIS3', dec=0.):
    for k in range(n): a = 2*pi*k/n+dec; tour([(x-.01,ray),(x+.022,ray),(x+.028,ray*.86)], M[mat], (0,r*math.cos(a),r*math.sin(a)), n=6, nom='ecrou')
def compresseur():
    _fond(-.04, .44); tour([(-.04,.45),(.37,.45),(.392,.442),(.392,.430),(.30,.408),(-.04,.408)], M['GRIS3'], ferme=True, n=96, nom='virole')
    aubage(.275, 38, .150, .404, .100, .55, .92, simple('acier pale', (.66,.66,.65), .40, 1)); aubage(.13, 31, .150, .404, .110, -.60, -.85, simple('acier pale sombre', (.34,.34,.34), .42, 1))
    tour([(-.04,.152),(.322,.152),(.335,.143),(.335,.104),(.312,.098),(.312,.004)], M['GRIS2'], n=72, nom='moyeu'); _ronde(10, .1235, .335, .0105); tour([(.30,.040),(.338,.040),(.346,.034)], M['GRIS3'], n=6, nom='ecrou central')
def persienne(n=5):
    o = boite((3.45,-.42,.32), (1.10,.03,.74), simple('fond sombre', (.02,.018,.017), .6, 0, (1,.17,.01), .10), 0, nom='fond')
    for k in range(n): z = -.02+.68*(k+.5)/n; y = -.93*math.sqrt(1-((z-Z)/.93)**2); boite((3.45,y+.150,z), (1.10,.22,.052), M['GRIS'], .016, (.62,0,0), 'lamelle')
    for x in (3.22, 3.68): boite((x,-.60,.32), (.030,.16,.72), M['GRIS3'], .006, nom='nervure')
def hublot():
    tour([(.0,.30),(.02,.30)], feu('feu hublot', 1.1, larg=.50), n=64, nom='feu'); v = verre_mat(); q = rouvrir(v).p.inputs; q['Coat Weight'].default_value = 0; q['IOR'].default_value = 1.04; q['Roughness'].default_value = .12; q['Base Color'].default_value = (.95,.80,.62,1); tour([(.02,.262),(.31,.262),(.345,.292),(.372,.306),(.380,.318),(.380,.425),(.360,.440),(.02,.440)], M['GRIS2'], ferme=True, n=96, nom='bride')
    tour([(.285,.262),(.318,.21),(.336,.11),(.340,.004)]+[(.322,.004),(.318,.11),(.300,.205),(.270,.262)], v, n=72, nom='verre'); _ronde(12, .371, .380, .024)
    for y in (-.105, 0, .105): boite((.352,y,0), (.022,.024,2*math.sqrt(.30**2-y*y)), M['GRIS3'], .007, nom='barreau')
def trappe(o):
    x0, x1, z0, z1, r = PANNEAU; vis_plates(o, [(x, z) for x in (x0+.12, (x0+x1)/2, x1-.12) for z in (z0+.085, z1-.085)], .038); cable([(3.29,-.80,.33),(3.33,-.905,.33),(3.59,-.905,.33),(3.63,-.80,.33)], .020, M['GRIS3'], nom='poignee')
def flanc_piece(o):
    f = FLANC[0]
    if f == 'B': return persienne()
    if f == 'D': return trappe(o)
    deplacer({'A': compresseur, 'C': hublot}.get(f, turbine_flanc), Matrix.Translation((3.35,-.42,.32)) @ Matrix.Rotation(-pi/2, 4, 'Z'))
def tA(): oA()
def corps(fin, coupes, ajouts=(), avant=((5.66,.62),(5.66,-.08))):
    """La coque validee (melange A + C). fin : dernieres sections de la coque, coupes : creux de la bouche."""
    c = Coque([(.30,.22,.34,.42),(.9,.24,.56,.62),(2.2,Z,.84,.86),(3.5,Z,.93,.93),(4.6,Z,.87,.87),(5.5,Z,.74,.74)]+[(f[0],f[1],f[2],f[-1]) for f in fin], 'GRIS')
    q = quille([(.70,.30),(.56,-.24),(.95,-.78),(1.60,-1.16),(2.25,-1.20),(2.85,-1.05),(3.5,-1.12),(4.10,-1.05),(4.55,-.62),(4.9,-.1),(4.0,.3)], .52)
    O = [(4.62+k*.25, .43-.045*k) for k in range(4)]; T = [forme([(.92,-.12),(1.34,-.14),(1.42,-.42),(1.30,-.72),(1.02,-.52),(.84,-.30)]), forme([(1.98,-.38),(2.72,-.44),(2.84,-.68),(2.66,-.88),(2.02,-.88),(1.86,-.66)]), forme([(3.36,-.56),(3.86,-.56),(4.06,-.70),(3.84,-.92),(3.42,-.94),(3.26,-.76)])]
    for s in (-1, 1): T += percer(s)+[oblong(1.50,2.74,.46,.82,1.0,s*.85), oblong(1.50,2.74,-.03,.33,1.0,s*.93)]+[oblong(x,x+.13,Z-h,Z+h,1.0,s*.75) for x, h in O]
    o = fondre([c.o, q]+list(ajouts), T+list(coupes), 'GRIS', .0085, 95)
    tour([(4.50,.71),(5.0,.655),(5.52,.565)], M['FOYER'], (0,0,Z), n=96, nom='foyer'); detente(2.10,-.41)
    def flanc():
        capsule(1.60,2.64,.140,-.53,.64); capsule(1.60,2.64,.140,-.63,.15); vis_plates(o, [(2.82,.86),(3.90,.86),(2.82,-.16),(4.36,.86),(4.36,-.22),*avant], .030)
        p, n = toucher(o, 1.04, .34); deplacer(lambda: manometre(0,0,0,.15,2.4), Matrix.Translation(p) @ Vector((0,-1,0)).rotation_difference(n).to_matrix().to_4x4() @ Matrix.Translation((0,.055,0)))
        flanc_piece(o)
    flanc(); deplacer(flanc, Matrix.Scale(-1, 4, (0,1,0)))
    marque = lambda k: _ecrit('57', (k*2.12,-.53-.140+.004,.64), .135, M['ENCRE'], prof=.012)
    marque(1); deplacer(lambda: marque(-1), Matrix.Rotation(pi, 4, 'Z')); return o
def rond(x0, r0, x1, r1, ev=.13): return tour([(x0,r0),(x1-.09,r1),(x1+.03,r1+ev*.55),(x1+.14,r1+ev*1.6)], M['GRIS'], (0,0,Z), n=96)
def mE():
    corps([(6.15,Z,.62)], [tour([(-.60,.47),(.26,.47),(.36,.60)], M['GRIS'], (5.85,0,Z), n=72)]); coeur(6.17, Z, .48, .85)

# ---------- bouches sur la coque validee ----------
def chemise(pts, mat, ep=.012):
    """Paroi ouverte aux deux bouts (tour() ferme les siens)."""
    return tour(list(pts)+[(x, r-ep) for x, r in list(pts)[::-1]], M[mat], (0,0,Z), ferme=True, n=96, nom='chemise')
def nA():
    """Les petales : tuyere de chasseur fermee, le feu passe entre les volets."""
    n = 12; F = []
    for k in range(n): f = profil([(5.88,-.012),(5.94,-.024),(6.30,-.028),(6.46,-.036),(6.80,-.20),(6.80,.20),(6.46,.036),(6.30,.028),(5.94,.024),(5.88,.012)], .60, M['GRIS'], 'fente', y=-.72, bev=0); f.matrix_world = Matrix.Translation((0,0,Z)) @ Matrix.Rotation(2*pi*(k+.5)/n, 4, 'X'); F.append(f)
    corps([(5.85,Z,.70),(6.15,Z,.62),(6.56,Z,.50)], [tour([(5.40,.44),(5.95,.52),(6.60,.37),(6.75,.345)], M['GRIS'], (0,0,Z), n=96)]+F, avant=((5.62,.64),(5.62,-.10)))
    chemise([(5.55,.535),(5.95,.550),(6.36,.440)], 'LAVE'); coeur(6.44, Z, .43, .85, 18)
def nB():
    """Le bruleur : gorge grande ouverte, barres en etoile, anneaux de feu et couronne de dards bleus."""
    corps([(5.90,Z,.69),(6.30,Z,.67)], [rond(5.45,.55,6.30,.565,.07)]); x = 5.78
    tour([(5.47,.02),(5.47,.56)], M['LAVE'], (0,0,Z), n=96, nom='fond'); chemise([(5.46,.565),(6.05,.565)], 'PAROI')
    for R in (.21, .345, .48): tore(R, .024, M['GRIS3'], (x,0,Z)); tore(R, .013, M['COEUR'], (x+.022,0,Z))
    for k in range(16):
        a = 2*pi*k/16; b = boite((0,0,0), (.07,.030,.43), M['GRIS2'], .010, nom='barre'); b.matrix_world = Matrix.Translation((x-.03,0,Z)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0,0,.345))
        for R in ((.48,) if k%2 else (.345,)): c = (x+.03, R*math.sin(a+pi/16), Z+R*math.cos(a+pi/16)); tour([(-.05,.034),(.03,.034),(.05,.024)], M['GRIS2'], c, n=24, nom='bec'); tour(courbe([(0,.012),(.03,.024),(.11,.016),(.24,.001)]), M['DARD'], (c[0]+.05,c[1],c[2]), n=14, nom='dard')
    tour(courbe([(-.18,.15),(.02,.15),(.14,.11),(.20,.004)]), M['GRIS2'], (x,0,Z), n=48, nom='dome')
def nC():
    """La gueule : le nez se referme comme un requin et s'ouvre sur les cotes, avec des dents de metal."""
    zc, cx = Z-.03, 5.74; ouv = lambda x: max(0, x-cx); haut = lambda x: zc+.02+.24*ouv(x); bas = lambda x: zc-.02-.46*ouv(x)
    pts = [(cx,zc)]+[(x, haut(x)) for x in (6.0,6.4,7.4)]+[(x, bas(x)) for x in (7.4,6.4,6.0)]
    o = corps([(5.85,Z,.70),(6.25,Z,.62),(6.60,Z-.01,.49),(6.86,Z-.03,.31),(6.97,Z-.04,.12)], [profil(pts, 3, M['GRIS'], 'gueule', bev=0), tour(courbe([(5.42,.44),(5.9,.53),(6.3,.45),(6.60,.31),(6.72,.10)]), M['GRIS'], (0,0,Z-.01), n=72)], avant=((5.56,.66),(5.56,-.12)))
    tour([(5.44,.02),(5.44,.46)], M['LAVE'], (0,0,Z), n=64, nom='gorge'); chemise(courbe([(5.43,.450),(5.9,.540),(6.10,.515)]), 'PAROI')
    tour(courbe([(5.42,.20),(5.72,.23),(5.98,.15),(6.14,.03),(6.17,.004)]), M['GRIS2'], (0,0,Z-.04), n=48, nom='bulbe')
    for s in (1, -1):
        N = 19 if s > 0 else 17
        for k in range(N):
            t = -1+2*k/(N-1) if s > 0 else -.94+1.88*k/(N-1); a = t*1.95; C = Vector((6.12,0,0)); d = Vector((math.cos(a), math.sin(a), 0)); f = haut if s > 0 else bas; q = C+d*3; best = None
            for m in range(60):                       # du dehors vers l'axe, en suivant le bord de la machoire
                r = 1.05-m*.012; w = C+d*r; z = f(w.x)+s*.035; ok, h, nn, _ = o.closest_point_on_mesh(Vector((w.x,w.y,z)))
                if ok and (h-Vector((w.x,w.y,z))).dot(nn) >= -.004: best = (w, z); break
            if not best or best[0].x < cx+.13: continue
            w, z = best; g = min(1, .45+.9*ouv(w.x)); L = (.17 if k%2 else .125)*g; tour([(-.030,.036*g),(.0,.044*g),(L*.45,.030*g),(L,.003)], M['DENT'], tuple(Vector((w.x,w.y,z-s*.022))-d*.085), n=20, nom='dent').rotation_euler = (0, pi/2 if s > 0 else -pi/2, 0)
def lobes(xs, n, mat, nom, a0=0, seg=192, bouts=True):
    """Volume a lobes : xs = [(x, rayon, amplitude)]."""
    bm = bmesh.new(); an = [[bm.verts.new((x, (R+A*math.cos(n*t+a0))*math.sin(t), Z+(R+A*math.cos(n*t+a0))*math.cos(t))) for t in [2*pi*k/seg for k in range(seg)]] for x, R, A in xs]
    for a, b in zip(an, an[1:]):
        for k in range(seg): bm.faces.new((a[k], a[(k+1)%seg], b[(k+1)%seg], b[k]))
    if bouts: bm.faces.new(an[0][::-1]); bm.faces.new(an[-1])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); o = depuis_bm(bm, nom, mat, 0)
    for f in o.data.polygons: f.use_smooth = len(f.vertices) == 4
    return o
def nD():
    """La fleur : la levre ondule comme un melangeur de reacteur, une etoile de feu au fond."""
    X = lambda p, e: [(x, R-e, A) for x, R, A in p]; P = [(5.55,.64,0),(5.75,.645,.012),(5.95,.645,.040),(6.15,.64,.072),(6.32,.635,.095),(6.48,.63,.105)]
    corps([(5.80,Z,.68)], [lobes([(5.38,.46,0)]+X(P[1:], .125)+[(6.62,.52,.105)], 8, M['GRIS'], 'creux')], [lobes(P, 8, M['GRIS'], 'fleur')], avant=((5.62,.63),(5.62,-.09)))
    tour([(5.40,.02),(5.40,.47)], M['LAVE'], (0,0,Z), n=64, nom='fond'); I = [(5.40,.20,.0),(5.70,.235,.03),(6.0,.25,.065),(6.16,.25,.075)]
    lobes(I, 8, M['GRIS2'], 'etoile', pi); lobes([(6.10,.215,.070),(6.166,.215,.070)], 8, M['LAVE'], 'feu etoile', pi); tour(courbe([(6.10,.13),(6.20,.125),(6.32,.07),(6.40,.004)]), M['GRIS2'], (0,0,Z), n=48, nom='bulbe')
    for k in range(8): a = 2*pi*(k+.5)/8; b = boite((0,0,0), (.30,.022,.30), M['GRIS3'], .006, nom='aube'); b.matrix_world = Matrix.Translation((5.72,0,Z)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Translation((0,0,.37))
# ---------- bouches de vrai moteur : chasseur et fusee ----------
def secteur(ext, ep, a, larg, mat, n=7, nom='volet'):
    """Volet : tranche de tole courbe. ext = [(x, rayon)...], ep epaisseur, a angle du milieu, larg largeur en radians."""
    L = list(ext)+[(x, r-ep) for x, r in list(ext)[::-1]]; bm = bmesh.new(); an = []
    for k in range(n): t = a-larg/2+larg*k/(n-1); an.append([bm.verts.new((x, r*math.sin(t), Z+r*math.cos(t))) for x, r in L])
    m = len(L)
    for u, v in zip(an, an[1:]):
        for k in range(m): bm.faces.new((u[k], u[(k+1)%m], v[(k+1)%m], v[k]))
    bm.faces.new(an[0]); bm.faces.new(an[-1][::-1]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces); return depuis_bm(bm, nom, mat, .006)
def braise_fond(nom, x0, x1, base=(.20,.20,.205), force=2.0):
    """Metal qui rougeoie au fond (x0) et refroidit vers le bord (x1)."""
    m = gris(nom, base, .34); g = rouvrir(m); e = g.op('MULTIPLY', g.rampe(axe(g,0), x0, x1, 1, 0), g.rampe(g.bruit(6,6), .25, .65, .75, 1))
    g.l(degrade(g, e, [(0,(0,0,0)),(.35,(.10,.006,.0)),(.70,(.75,.13,.003)),(1,(1,.42,.05))]), g.p.inputs['Emission Color']); g.p.inputs['Emission Strength'].default_value = force; return m
def bruleur(x, R, n=14):
    """Fond de postcombustion : feu, barres en etoile, deux anneaux, dome."""
    tour([(x-.20,.02),(x-.20,R*1.04)], M['LAVE'], (0,0,Z), n=80, nom='fond')
    for q in (.50, .82): tore(R*q, .022, M['GRIS3'], (x,0,Z)); tore(R*q, .010, M['COEUR'], (x+.020,0,Z))
    for k in range(n): b = boite((0,0,0), (.06,.024,R*.72), M['GRIS2'], .008, nom='barre'); b.matrix_world = Matrix.Translation((x-.03,0,Z)) @ Matrix.Rotation(2*pi*k/n, 4, 'X') @ Matrix.Translation((0,0,R*.64))
    tour(courbe([(-.16,R*.30),(.0,R*.30),(.12,R*.21),(.19,.004)]), M['GRIS2'], (x,0,Z), n=48, nom='dome')
def oA(ouvert=0):
    """Le chasseur : volets qui se chevauchent, resserres, puis volets interieurs jusqu'au col."""
    O_ = lambda P: [(x, r+.105*ouvert*min(1, max(0, (x-5.86)/.78))) for x, r in P]
    corps([(5.66,Z,.70),(5.80,Z,.675)], [tour([(5.36,.60),(5.78,.60),(5.90,.64)], M['GRIS'], (0,0,Z), n=96)], avant=((5.62,.64),(5.62,-.10))); n = 15; w = 2*pi/n
    for k in range(n):
        a = k*w; secteur(O_([(5.66,.592),(5.78,.632),(5.95,.640),(6.25,.598),(6.52,.538),(6.66,.500)]), .026, a, w*.84, M['GRIS'])
        secteur(O_([(5.68,.572),(5.80,.606),(5.95,.612),(6.25,.570),(6.50,.512),(6.60,.485)]), .020, a+w/2, w*.62, M['GRIS2'], nom='joint')
        secteur(O_([(5.72,.560),(5.92,.490),(6.10,.440),(6.24,.440),(6.64,.478)]), .018, a+w/2, w*.93, M['TUYERE'], nom='volet interieur')
    bruleur(5.70, .53)
def cloche(p, L, r0, r1, n=0, cercles=4, ep=.018):
    """Tuyere de fusee : col, evasement en cloche, tubes de refroidissement, cerclages."""
    f = [(L*k/14, r0+(r1-r0)*math.sin(pi/2*(k/14))**.82) for k in range(15)]; p = Vector(p)
    tour([(x, r) for x, r in f]+[(x, r-ep) for x, r in f[::-1]], M['TUYERE'], p, n=96, ferme=True, nom='cloche')
    if n: lobes([(p.x+x, r+.010, .008) for x, r in f], n, M['GRIS'], 'tubes', seg=n*8, bouts=False); lobes([(p.x+x, r-ep-.005, .006) for x, r in f], n, M['TUYERE'], 'tubes dedans', seg=n*8, bouts=False)
    for k in range(1, cercles+1): x, r = f[min(14, round(14*k/(cercles+.35)))]; tore(r+(.024 if n else .006), .017 if n else .010, M['GRIS2'], (p.x+x,p.y,p.z))
    tore(r1-ep*.2, .024 if n else .014, M['GRIS'], (p.x+L,p.y,p.z))
def oB():
    """La fusee : une seule grande cloche cerclee qui sort de la coque."""
    corps([(5.70,Z,.69),(5.98,Z,.645)], [rond(5.40,.50,5.98,.555,.06)], avant=((5.62,.64),(5.62,-.10)))
    cloche((5.66,0,Z), 1.04, .25, .605, 72); tour([(5.50,.02),(5.50,.52)], M['GRIS3'], (0,0,Z), n=64); tour([(5.665,.02),(5.665,.262)], M['LAVE'], (0,0,Z), n=64, nom='col')
    tour([(5.66,.10),(5.70,.10),(5.71,.085)], M['GRIS3'], (0,0,Z), n=40, nom='injecteur'); tour([(5.70,.02),(5.714,.075)], M['COEUR'], (0,0,Z), n=32)
    for k in range(8): a = 2*pi*(k+.5)/8; cable([(5.52,.47*math.sin(a),Z+.47*math.cos(a)),(5.80,.50*math.sin(a),Z+.50*math.cos(a)),(5.93,.475*math.sin(a),Z+.475*math.cos(a))], .026, M['GRIS2'], nom='conduite')
def oC():
    """La grappe : sept petites tuyeres de fusee serrees dans la coque."""
    corps([(5.75,Z,.70),(6.22,Z,.685)], [rond(5.72,.615,6.22,.630,.05)], avant=((5.62,.64),(5.62,-.10))); tour([(5.70,.02),(5.86,.02),(5.86,.628)], M['GRIS3'], (0,0,Z), n=96, nom='plaque')
    for k in range(7):
        a = 2*pi*k/6; y, z = (0, Z) if k == 6 else (.415*math.sin(a), Z+.415*math.cos(a)); L = .56 if k == 6 else .47
        tour([(5.84,.14),(5.90,.14),(5.93,.10)], M['GRIS2'], (0,y,z), n=40, nom='culot'); cloche((5.86,y,z), L, .080, .196, 0, 3, .014); tour([(5.875,.01),(5.875,.074)], M['COEUR'], (0,y,z), n=32, nom='col')
        if k < 6: b = a+pi/6; tour([(5.84,.045),(5.98,.045),(6.0,.034)], M['GRIS2'], (0,.545*math.sin(b),Z+.545*math.cos(b)), n=24, nom='verin')
def oD():
    """La tuyere plate : la coque s'aplatit en deux volets pointus, le feu sort par une fente."""
    H = lambda P: [(x, Z+h) for x, h in P]+[(x, Z-h) for x, h in P[::-1]]
    plan = profil([(6.42,.95),(6.42,.70),(6.93,.12),(6.93,-.12),(6.42,-.70),(6.42,-.95),(7.6,-.95),(7.6,.95)], 3, M['GRIS'], 'chevron', bev=0); plan.matrix_world = Matrix.Translation((0,0,Z)) @ Matrix.Rotation(pi/2, 4, 'X')
    corps([(5.85,Z,.70,.62),(6.20,Z,.685,.48),(6.55,Z,.67,.37),(7.0,Z,.65,.29)], [profil(H([(5.45,.34),(5.95,.27),(6.35,.165),(7.4,.20)]), 1.04, M['GRIS'], 'fente', bev=0), profil(H([(6.30,.05),(6.42,.155),(7.4,.20)]), 3, M['GRIS'], 'cotes', bev=0), plan], avant=((5.58,.64),(5.58,-.10)))
    boite((5.47,0,Z), (.02,1.02,.64), M['LAVE'], 0, nom='fond')
    for k in range(9): boite((5.86,-.44+k*.11,Z), (.44,.018,.56), M['TUYERE'], .006, nom='ailette')
    for s in (-1, 1): boite((5.92,0,Z+s*.095), (.10,1.0,.030), M['GRIS2'], .012, nom='rampe'); boite((5.975,0,Z+s*.095), (.012,.98,.012), M['COEUR'], 0, nom='feu rampe')
    for s in (-1, 1):
        for k in range(5): y = -.40+k*.20; x1 = 6.42+.51*(1-min(1, max(0, abs(y)-.12)/.58))-.06; cable([(6.32,y,Z+s*.176),(x1,y,Z+s*(.164+(x1-6.35)*.033+.004))], .009, M['GRIS3'], nom='nervure')
def feu(nom, force, centre=.0, larg=.42):
    """Vrai feu : langues claires et sombres melangees, plus sombre loin du centre."""
    g = G(nom); d = g.n('ShaderNodeMath', operation='ABSOLUTE'); g.l(g.op('SUBTRACT', axe(g,2), Z), d.inputs[0]); n = g.rampe(g.bruit(5, 9, .62, (1,1,.55)), .34, .66, 0, .75); e = g.op('ADD', g.rampe(d.outputs[0], .06, larg, 0, .5), n)
    c = degrade(g, e, FEUX); g.p.inputs['Base Color'].default_value = (.01,.004,.002,1); g.l(c, g.p.inputs['Emission Color']); g.p.inputs['Emission Strength'].default_value = force; return g.m
# ---------- la flamme : vrais volumes de feu, volets ouverts ----------
class Feu(G):
    """Volume de feu autour de l'axe X. u : avancee 0-1, rho : distance a l'axe, coordonnees deja tordues par le vent."""
    def __init__(s, nom, x0, L, vent=.0, ech=1.6, etire=.45):
        super().__init__(nom); s.x0, s.L = x0, L; P = s.pos.outputs['Position']
        if vent:
            mp = s.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (etire,1,1); s.l(P, mp.inputs[0]); b = s.n('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = ech; b.inputs['Detail'].default_value = 5; s.l(mp.outputs[0], b.inputs['Vector'])
            c = s.n('ShaderNodeVectorMath', operation='SUBTRACT'); s.l(b.outputs['Color'], c.inputs[0]); c.inputs[1].default_value = (.5,.5,.5); k = s.n('ShaderNodeVectorMath', operation='SCALE'); s.l(c.outputs[0], k.inputs[0]); s.l(s.rampe(axe(s,0), 6.55, 6.55+L*.55, 0, vent), k.inputs['Scale'])
            d = s.n('ShaderNodeVectorMath', operation='ADD'); s.l(P, d.inputs[0]); s.l(k.outputs[0], d.inputs[1]); P = d.outputs[0]
        e = s.n('ShaderNodeSeparateXYZ'); s.l(P, e.inputs[0]); s.P = P; s.X = s.mm('SUBTRACT', e.outputs[0], x0); s.y = e.outputs[1]; s.z = s.mm('SUBTRACT', e.outputs[2], Z)
        s.u = s.mm('DIVIDE', s.X, L); s.rho = s.mm('SQRT', s.mm('ADD', s.mm('MULTIPLY', s.y, s.y), s.mm('MULTIPLY', s.z, s.z))); s.ombres = []
    def mm(s, o, a, b=None):
        m = s.n('ShaderNodeMath', operation=o)
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): m.inputs[i].default_value = v
            else: s.l(v, m.inputs[i])
        return m.outputs[0]
    def profil(s, pts, f=None): return degrade(s, f or s.u, [(p,(v,v,v)) for p, v in pts])
    def grain(s, ech, det=6, rug=.6, etire=.4):
        mp = s.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (etire,1,1); s.l(s.P, mp.inputs[0]); b = s.n('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = ech; b.inputs['Detail'].default_value = det; b.inputs['Roughness'].default_value = rug; s.l(mp.outputs[0], b.inputs['Vector']); return b.outputs[0]
    def brule(s, col, force, k=1.):
        e = s.n('ShaderNodeEmission'); s.l(s.mm('MULTIPLY', force, k), e.inputs['Strength'])
        if isinstance(col, tuple): e.inputs['Color'].default_value = (*col, 1)
        else: s.l(col, e.inputs['Color'])
        s.ombres.append(e.outputs[0])
    def fumee(s, dens, k, col=(.02,.018,.016)):
        v = s.n('ShaderNodeVolumePrincipled'); v.inputs['Color'].default_value = (*col, 1); s.l(s.mm('MULTIPLY', dens, k), v.inputs['Density']); s.ombres.append(v.outputs[0])
    def fini(s, dom, n=64):
        a = s.ombres[0]
        for b in s.ombres[1:]: q = s.n('ShaderNodeAddShader'); s.l(a, q.inputs[0]); s.l(b, q.inputs[1]); a = q.outputs[0]
        out = s.t.nodes.get('Material Output'); s.t.nodes.remove(s.p); s.l(a, out.inputs['Volume']); return tour(dom, s.m, (0,0,Z), n=n, nom='flamme')
def lueur(x, col, w, r=.35):
    l = bpy.data.lights.new('lueur', 'POINT'); l.color = col; l.energy = w; l.shadow_soft_size = r; o = bpy.data.objects.new('lueur', l); o.location = (x,-.35,Z+.1); bpy.context.scene.collection.objects.link(o)
def etincelles(n, x0, ouv, L, mat, r=.007):
    for k in range(n):
        d = Vector((1, random.gauss(0,ouv), random.gauss(0,ouv))).normalized(); s = L*random.random()**.8; q = Vector((x0,0,Z))+d*s; q.z -= .10*(s/L)**2; e = random.uniform(.03,.16); oriente(tour([(-e,.001),(0,r*random.uniform(.6,1.3)),(e*.25,.001)], mat, q, n=6, nom='etincelle'), d+Vector((0,0,-.10*s/L)))
DOM = [(5.98,.30),(6.24,.42),(6.66,.555)]
def pA():
    """Les diamants : jet droit et supersonique, losanges de feu dans un fourreau bleu."""
    oA(1); g = Feu('diamants', 6.02, 4.9, .10, 2.2); R = g.mm('MULTIPLY', g.profil([(0,.74),(.13,1),(.5,.72),(.85,.34),(1,.0)]), .56); q = g.mm('DIVIDE', g.rho, g.mm('MAXIMUM', R, .001))
    f = g.mm('FRACT', g.mm('ADD', g.mm('DIVIDE', g.X, .66), .05)); tri = g.mm('SUBTRACT', 1., g.mm('ABSOLUTE', g.mm('SUBTRACT', g.mm('MULTIPLY', f, 2.), 1.))); rd = g.mm('MULTIPLY', g.mm('MULTIPLY', g.mm('ADD', g.mm('MULTIPLY', tri, .90), .10), .35), g.profil([(0,1),(.5,.8),(.95,.15),(1,0)])); dq = g.mm('DIVIDE', g.rho, g.mm('MAXIMUM', rd, .001)); los = g.rampe(dq, .62, 1.0, 1, 0); st = g.rampe(g.grain(5, 4, .5, .15), .3, .7, .55, 1.2); fin = g.profil([(0,1),(.7,.8),(1,0)])
    g.brule((1,.40,.05), g.mm('MULTIPLY', g.mm('MULTIPLY', los, fin), st), 8.); g.brule((1,.85,.62), g.mm('MULTIPLY', g.rampe(dq, .0, .5, 1, 0), fin), 9.)
    bord = g.mm('MULTIPLY', g.rampe(q, .55, .95, 0, 1), g.rampe(q, .92, 1.0, 1, 0)); g.brule((.05,.13,1), g.mm('MULTIPLY', g.mm('MULTIPLY', g.mm('ADD', g.mm('MULTIPLY', g.rampe(q, .2, 1.0, 1, 0), .35), bord), fin), st), 3.2); g.brule((1,.20,.03), g.mm('MULTIPLY', g.rampe(q, .1, .9, 1, 0), g.profil([(0,1),(.35,.35),(.9,.12),(1,0)])), 2.0)
    g.fini(DOM+[(7.0,.64),(9.0,.60),(10.95,.30)]); lueur(7.3, (1,.45,.16), 70)
def pB():
    """Le dragon : grosse gerbe de lance-flammes, langues qui roulent, fumee noire."""
    oA(1); g = Feu('dragon', 6.02, 4.7, 1.45, 1.5, .55); R = g.mm('MULTIPLY', g.profil([(0,.28),(.13,.38),(.45,.74),(.8,1),(1,.70)]), 1.25); q = g.mm('DIVIDE', g.rho, R); n = g.grain(2.6, 10, .66, .42)
    corps_ = g.rampe(g.mm('ADD', g.mm('SUBTRACT', 1., q), g.mm('MULTIPLY', g.mm('SUBTRACT', n, .52), g.profil([(0,.05),(.22,.75),(.6,1),(1,1)]))), .10, .62); T = g.mm('MULTIPLY', corps_, g.profil([(0,1),(.35,.92),(.75,.62),(.93,.22),(1,.0)])); T = g.mm('MULTIPLY', T, g.rampe(g.grain(3.4, 9, .68, .38), .40, .60, .06, 1.25))
    g.brule(degrade(g, T, [(0,(.30,.02,.0)),(.15,(.85,.12,.002)),(.38,(1,.32,.012)),(.70,(1,.52,.05)),(1,(1,.74,.20))]), g.mm('POWER', T, 1.7), 11.)
    g.fumee(g.mm('MULTIPLY', g.rampe(corps_, .0, .20, 0, 1), g.profil([(0,0),(.35,.05),(.75,.8),(.92,.7),(1,0)])), 2.4); g.fini(DOM+[(7.2,.95),(8.3,1.5),(10.0,1.85),(11.0,1.7)]); lueur(7.4, (1,.36,.08), 130, .6); etincelles(60, 6.7, .20, 4.6, M['COEUR'], .010)
def pC():
    """La lance : le vrai chalumeau, dard blanc et bleu, fin comme une lame, gerbe d'etincelles."""
    oA(1); g = Feu('lance', 6.02, 5.0, .06, 3.0); R = g.mm('MULTIPLY', g.profil([(0,.70),(.13,1),(.40,.62),(1,.0)]), .50); q = g.mm('DIVIDE', g.rho, g.mm('MAXIMUM', R, .001)); st = g.rampe(g.grain(6, 4, .5, .10), .3, .7, .5, 1.2)
    dard = g.mm('MULTIPLY', g.profil([(0,.55),(.10,1),(.30,.72),(.62,.0),(1,0)]), .24); dq = g.mm('DIVIDE', g.rho, g.mm('MAXIMUM', dard, .001)); ici = g.profil([(0,1),(.60,1),(.63,0),(1,0)])
    g.brule((.55,.85,1), g.mm('MULTIPLY', g.rampe(dq, .55, 1.0, 1, 0), ici), 16.); g.brule((.06,.30,1), g.mm('MULTIPLY', g.rampe(dq, .8, 1.5, 1, 0), ici), 7.)
    g.brule((.10,.16,1), g.mm('MULTIPLY', g.mm('MULTIPLY', g.rampe(q, .1, 1.0, 1, 0), st), g.profil([(0,1),(.6,.6),(1,0)])), 2.6); g.fini(DOM+[(7.2,.56),(9.0,.40),(11.0,.10)]); lueur(7.2, (.30,.55,1), 80); etincelles(130, 8.7, .30, 2.6, M['COEUR'], .008)
def pD():
    """La tornade : trois langues de feu qui s'enroulent autour d'un coeur bleu."""
    oA(1); g = Feu('tornade', 6.02, 4.9, .62, 2.2, .5); Rc = g.mm('MULTIPLY', g.profil([(0,.42),(.13,.50),(.55,.82),(1,1)]), .66); w = g.mm('MULTIPLY', g.profil([(0,.55),(.4,.85),(1,1)]), .19)
    ph = g.mm('SUBTRACT', g.mm('MULTIPLY', g.mm('ARCTAN2', g.z, g.y), 3.), g.mm('MULTIPLY', g.X, 4.6)); cr = g.mm('POWER', g.mm('ADD', g.mm('MULTIPLY', g.mm('COSINE', ph), .5), .5), 4.2); an = g.mm('DIVIDE', g.mm('SUBTRACT', g.rho, Rc), w); an = g.mm('EXPONENT', g.mm('MULTIPLY', g.mm('MULTIPLY', an, an), -1.)); fin = g.profil([(0,.7),(.10,1),(.65,.75),(.92,.18),(1,0)])
    T = g.mm('MULTIPLY', g.mm('MULTIPLY', g.mm('MULTIPLY', cr, an), fin), g.rampe(g.grain(3.8, 9, .68, .40), .38, .60, .10, 1.35)); g.brule(degrade(g, T, [(0,(.35,.02,.0)),(.12,(.9,.13,.002)),(.36,(1,.33,.012)),(.70,(1,.52,.05)),(1,(1,.76,.22))]), g.mm('POWER', T, 1.35), 19.)
    g.brule((.10,.28,1), g.mm('MULTIPLY', g.rampe(g.rho, .02, .24, 1, 0), g.profil([(0,1),(.5,.6),(.85,.1),(1,0)])), 5.); g.brule((1,.16,.006), g.mm('MULTIPLY', g.rampe(g.mm('DIVIDE', g.rho, Rc), .3, 1.3, 1, 0), g.mm('MULTIPLY', fin, g.rampe(g.grain(3, 8, .65, .4), .42, .62, 0, 1.2))), 1.1); g.fini(DOM+[(7.0,.74),(9.0,1.15),(10.95,1.30)]); lueur(7.4, (1,.40,.12), 100, .5); etincelles(45, 6.7, .16, 4.4, M['COEUR'], .009)
def pE():
    """Melange C + D : le dard du chalumeau au centre, trois langues de feu qui s'enroulent autour, bleues a la sortie puis orange, etincelles au bout."""
    oA(1); g = Feu('lance tornade', 6.02, 4.9, .50, 2.2, .5); fin = g.profil([(0,.6),(.12,1),(.62,.85),(.90,.25),(1,0)])
    dard = g.mm('MULTIPLY', g.profil([(0,.55),(.10,1),(.35,.80),(.80,.0),(1,0)]), .22); dq = g.mm('DIVIDE', g.rho, g.mm('MAXIMUM', dard, .001)); ici = g.profil([(0,1),(.78,1),(.81,0),(1,0)])
    g.brule((.55,.85,1), g.mm('MULTIPLY', g.rampe(dq, .50, 1.0, 1, 0), ici), 17.); g.brule((.05,.26,1), g.mm('MULTIPLY', g.rampe(dq, .8, 1.7, 1, 0), ici), 6.); g.brule((.07,.14,1), g.mm('MULTIPLY', g.rampe(g.rho, .05, .50, 1, 0), g.profil([(0,1),(.5,.6),(.9,.1),(1,0)])), 2.0)
    Rc = g.mm('MULTIPLY', g.profil([(0,.55),(.13,.66),(.55,.90),(.85,1),(1,.85)]), .62); w = g.mm('MULTIPLY', g.profil([(0,.45),(.4,.80),(1,1)]), .17)
    ph = g.mm('SUBTRACT', g.mm('MULTIPLY', g.mm('ARCTAN2', g.z, g.y), 3.), g.mm('MULTIPLY', g.X, 5.0)); cr = g.mm('POWER', g.mm('ADD', g.mm('MULTIPLY', g.mm('COSINE', ph), .5), .5), 4.6); an = g.mm('DIVIDE', g.mm('SUBTRACT', g.rho, Rc), w); an = g.mm('EXPONENT', g.mm('MULTIPLY', g.mm('MULTIPLY', an, an), -1.))
    T = g.mm('MULTIPLY', g.mm('MULTIPLY', g.mm('MULTIPLY', cr, an), fin), g.rampe(g.grain(3.8, 9, .68, .40), .38, .60, .12, 1.35)); feu_ = degrade(g, T, [(0,(.35,.02,.0)),(.12,(.9,.13,.002)),(.36,(1,.33,.012)),(.70,(1,.52,.05)),(1,(1,.76,.22))])
    g.brule(g.mel(g.rampe(g.u, .12, .30), (.10,.26,1), feu_), g.mm('POWER', T, 1.35), 19.); g.brule((1,.16,.006), g.mm('MULTIPLY', g.rampe(g.mm('DIVIDE', g.rho, Rc), .6, 1.35, 1, 0), g.mm('MULTIPLY', g.profil([(0,0),(.25,.2),(.6,1),(.9,.3),(1,0)]), g.rampe(g.grain(3, 8, .65, .4), .44, .62, 0, 1.2))), .9)
    g.fini(DOM+[(7.0,.78),(9.0,1.10),(10.95,1.15)]); lueur(7.0, (.40,.55,1), 45); lueur(8.4, (1,.42,.12), 90, .5); etincelles(120, 9.2, .30, 2.2, M['COEUR'], .008); etincelles(25, 6.8, .14, 2.6, M['COEUR'], .008)
# ---------- camouflages de l'arme amelioree (la version de base reste gris lisse) ----------
def _tordre(g, ech, amp, etire=(1,1,1)):
    """Position deformee par un bruit : veines et vagues naturelles."""
    mp = g.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = etire; g.l(g.pos.outputs['Position'], mp.inputs[0]); b = g.n('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = ech; b.inputs['Detail'].default_value = 4; g.l(mp.outputs[0], b.inputs['Vector'])
    c = g.n('ShaderNodeVectorMath', operation='MULTIPLY_ADD'); g.l(b.outputs['Color'], c.inputs[0]); c.inputs[1].default_value = (amp,)*3; g.l(mp.outputs[0], c.inputs[2]); return c.outputs[0]
def _sur(g, typ, vec, ech, sortie=0, **k):
    x = g.n(typ); q = {a: v for a, v in k.items() if a in ('feature',)}
    for a, v in q.items(): setattr(x, a, v)
    x.inputs['Scale'].default_value = ech; g.l(vec, x.inputs['Vector'])
    for a, v in k.items():
        if a not in q: x.inputs[a].default_value = v
    return x.outputs[sortie]
def habit(nom, f):
    """f(g) -> couleur, rugosite, metal, lumiere (ou None), force, relief (ou None). Joints de tole et creux ajoutes."""
    g = G(nom); c, r, me, em, fo, h = f(g); c = g.mel(g.op('MULTIPLY', g.rampe(g.creux(.20), .20, .85), .7), c, (.01,.01,.01)); jo = None
    for x in JOINTS['oA']:
        m = g.n('ShaderNodeMath', operation='SUBTRACT'); g.l(axe(g,0), m.inputs[0]); m.inputs[1].default_value = x; q = g.n('ShaderNodeMath', operation='ABSOLUTE'); g.l(m.outputs[0], q.inputs[0]); t = g.rampe(q.outputs[0], .006, .012, 1, 0); jo = t if jo is None else g.op('MAXIMUM', jo, t)
    if FLANC[0] == 'D': jo = g.op('MAXIMUM', jo, trait_panneau(g))
    g.l(g.mel(jo, c, (.01,.01,.01)), g.p.inputs['Base Color'])
    for k, v in (('Roughness', r), ('Metallic', me)):
        if isinstance(v, (int, float)): g.p.inputs[k].default_value = v
        else: g.l(v, g.p.inputs[k])
    if em is not None: g.l(g.mel(jo, em, (0,0,0)), g.p.inputs['Emission Color']); g.p.inputs['Emission Strength'].default_value = fo
    lis = g.op('SUBTRACT', 1., jo); g.relief(g.op('ADD', g.op('MULTIPLY', lis, .5), g.op('MULTIPLY', h, .5)) if h is not None else lis, .5, .012); return g.m
FEUX = [(.05,(1,.50,.06)),(.28,(1,.23,.008)),(.60,(.55,.045,.001)),(1,(.05,.002,.0))]
def teinte(stops, base=(.10,.095,.09)):
    """Change la couleur du feu interieur (ouies, turbine, bouche)."""
    FEUX[:] = stops; a, b, c = stops[0][1], stops[1][1], stops[2][1]; M['FOYER'] = feu('foyer teinte', 2.2); M['LAVE'] = feu('lave teinte', 1.9, larg=.9); M['COEUR'] = lum('coeur teinte', b, 5)
    M['TUYERE'] = gris('tuyere teinte', base, .34); g = rouvrir(M['TUYERE']); e = g.op('MULTIPLY', g.rampe(axe(g,0), 5.72, 6.55, 1, 0), g.rampe(g.bruit(6,6), .25, .65, .75, 1)); g.l(degrade(g, e, [(0,(0,0,0)),(.35,x_(c,.2)),(.70,x_(b,.8)),(1,a)]), g.p.inputs['Emission Color']); g.p.inputs['Emission Strength'].default_value = 2.
def qA():
    """La fonderie : croute noire qui craque sur du metal en fusion, de plus en plus vers la bouche."""
    def f(g):
        v = _tordre(g, 1.6, .55); d = _sur(g, 'ShaderNodeTexVoronoi', v, 1.75, 'Distance', feature='DISTANCE_TO_EDGE'); d2 = _sur(g, 'ShaderNodeTexVoronoi', v, 6.5, 'Distance', feature='DISTANCE_TO_EDGE'); av = g.rampe(axe(g,0), .6, 6.2, .10, 1); n = g.rampe(g.bruit(1.1,4), .40, .62)
        L = g.op('MULTIPLY', g.op('MULTIPLY', av, n), .036); a = g.op('SUBTRACT', 1., g.op('DIVIDE', d, g.op('ADD', L, .008))); b = g.op('MULTIPLY', g.op('SUBTRACT', 1., g.op('DIVIDE', d2, g.op('ADD', g.op('MULTIPLY', L, .45), .003))), g.op('MULTIPLY', av, n)); e = g.op('MULTIPLY', g.op('MAXIMUM', a, g.op('MULTIPLY', b, .45)), g.op('MULTIPLY', g.rampe(av, .1, .75, .12, 1), g.rampe(n, .0, .6, .25, 1)))
        em = degrade(g, e, [(0,(0,0,0)),(.10,(.22,.012,.0)),(.40,(.95,.15,.003)),(1,(1,.42,.04))]); return g.mel(g.rampe(g.bruit(7,8,.7), .35, .65), (.035,.033,.032), (.095,.088,.084)), g.rampe(g.bruit(9,6), .3, .7, .32, .60), .85, em, 2.3, g.op('SUBTRACT', g.rampe(d, .0, .10, .2, 1), g.op('MULTIPLY', g.bruit(12,8,.7), .15))
    M['GRIS'] = habit('fonderie', f); M['GRIS2'] = gris('fonte noire', (.07,.068,.066), .30); oA()
def qB(tir=False):
    """La trempe : acier poli bleui par la chaleur, paille, pourpre, bleu, comme un vrai echappement."""
    def f(g):
        def bosse(x, l): m = g.n('ShaderNodeMath', operation='SUBTRACT'); g.l(axe(g,0), m.inputs[0]); m.inputs[1].default_value = x; q = g.n('ShaderNodeMath', operation='ABSOLUTE'); g.l(m.outputs[0], q.inputs[0]); return g.rampe(q.outputs[0], 0, l, 1, 0)
        t = g.op('ADD', g.op('MAXIMUM', g.rampe(axe(g,0), 2.2, 6.7, 0, .92), g.op('MULTIPLY', bosse(3.35, 1.3), .62)), g.op('MULTIPLY', g.op('SUBTRACT', g.bruit(1.7,4,.5), .40), .55))
        return degrade(g, t, [(.0,(.56,.57,.58)),(.16,(.68,.60,.44)),(.30,(.85,.52,.14)),(.42,(.66,.22,.13)),(.53,(.46,.09,.40)),(.66,(.12,.14,.72)),(.80,(.08,.42,.80)),(.92,(.38,.62,.66)),(1,(.60,.50,.42))]), .31, 1, None, 0, None
    M['GRIS'] = habit('trempe', f); (pE if tir else oA)()
def qC():
    """La faille : noir miroir traverse de veines violettes et bleues, feu violet."""
    teinte([(.05,(.62,.45,1)),(.28,(.32,.08,1)),(.60,(.10,.008,.45)),(1,(.012,0,.05))], (.07,.06,.09))
    def f(g):
        v = _tordre(g, .9, 1.5, (.55,1,1)); a = _sur(g, 'ShaderNodeTexNoise', v, 1.5, 0, Detail=7., Roughness=.55); m = g.n('ShaderNodeMath', operation='ABSOLUTE'); s = g.n('ShaderNodeMath', operation='SUBTRACT'); g.l(a, s.inputs[0]); s.inputs[1].default_value = .5; g.l(s.outputs[0], m.inputs[0])
        zone = g.rampe(g.bruit(.75,3), .40, .60, .04, 1); fil = g.op('MULTIPLY', zone, g.op('POWER', g.rampe(m.outputs[0], .0, .040, 1, 0), 2.2)); voile = g.op('MULTIPLY', g.op('POWER', g.rampe(m.outputs[0], .0, .20, 1, 0), 2.2), .05); et = g.op('MULTIPLY', g.rampe(cellules(g, 16), .035, .075, 1, 0), g.rampe(g.bruit(2.2,3), .50, .60)); e = g.op('MAXIMUM', g.op('ADD', fil, voile), et)
        col = degrade(g, g.bruit(.9,3), [(.30,(.02,.30,1)),(.46,(.16,.07,1)),(.60,(.62,.04,.95)),(.72,(1,.10,.50))]); return (lambda c: g.mel(voile, c, (.05,.02,.12)))(g.mel(g.bruit(2), (.030,.026,.048), (.055,.046,.085))), .22, 1, g.mel(e, (0,0,0), col), 2.6, None
    M['GRIS'] = habit('faille', f); M['GRIS2'] = gris('violet sombre', (.10,.08,.17), .20); oA()
def qD():
    """Le damas : acier feuillete a vagues, pieces dorees."""
    def f(g):
        v = _tordre(g, 1.1, .62, (.50,1,1)); a = _sur(g, 'ShaderNodeTexNoise', v, 1.15, 0, Detail=2., Roughness=.35); m = g.n('ShaderNodeMath', operation='MULTIPLY'); g.l(a, m.inputs[0]); m.inputs[1].default_value = 26; q = g.n('ShaderNodeMath', operation='PINGPONG'); g.l(m.outputs[0], q.inputs[0]); q.inputs[1].default_value = .5; w = g.rampe(q.outputs[0], .12, .38)
        return g.mel(w, (.10,.10,.108), (.66,.65,.63)), g.rampe(q.outputs[0], .1, .4, .40, .28), 1, None, 0, g.op('MULTIPLY', w, .35)
    M['GRIS'] = habit('damas', f); o = gris('or', (.83,.50,.13), .20); M['GRIS2'] = o; M['GRIS3'] = gris('or sombre', (.42,.24,.06), .28); M['ENCRE'] = simple('gravure noire', (.02,.015,.01), .5); oA()
def pF():
    """Le tir valide, sur l'arme amelioree (la trempe)."""
    qB(True)

NOMS = dict(mA=mA, mB=mB, mC=mC, mD=mD, mE=mE, nA=nA, nB=nB, nC=nC, nD=nD, oA=oA, oB=oB, oC=oC, oD=oD, pA=pA, pB=pB, pC=pC, pD=pD, pE=pE, pF=pF, qA=qA, qB=qB, qC=qC, qD=qD, tA=tA, tB=tA, tC=tA, tD=tA)
JOINTS = dict(mA=(2.05,4.42), mB=(1.98,5.02), mC=(1.80,4.62,6.42), mD=(1.88,5.36), mE=(1.28,4.24,5.80), nA=(1.28,4.24,5.78), nB=(1.28,4.24,5.80), nC=(1.28,4.24), nD=(1.28,4.24), oA=(1.28,4.24), oB=(1.28,4.24), oC=(1.28,4.24,5.70), oD=(1.28,4.24,5.72))
def construire(n):
    FLANC[0] = n[1] if n[0] == 't' else 'D' if n[0] in 'opq' else ''      # D, la trappe : choix valide
    FEUX[:] = [(.05,(1,.50,.06)),(.28,(1,.23,.008)),(.60,(.55,.045,.001)),(1,(.05,.002,.0))]
    mat57(); G1, G2, G3 = (.52,.53,.54), (.36,.37,.38), (.13,.135,.14)
    M['GRIS'] = gris('gris lisse', G1, .33, JOINTS.get(n, JOINTS['oA'])); M['GRIS2'] = gris('gris bouteille', G2, .24); M['GRIS3'] = gris('gris sombre', G3, .30); M['ENCRE'] = simple('gravure', (.62,.62,.60), .55)
    for k in ('LAITON','ACIER','VIF','CUIVRE'): M[k] = M['GRIS3']
    M['BLANC'] = simple('cadran gris', (.30,.31,.31), .5); M['COEUR'] = lum('coeur', (1,.20,.012), 5); M['PAROI'] = chaud(gris('paroi', (.10,.095,.09), .4), 3.6, 6.3, 3.5)
    M['FOYER'] = feu('foyer', 1.9); M['LAVE'] = feu('lave', 1.5, larg=.9); M['DENT'] = gris('dent', (.66,.66,.64), .18)
    if n == 'mE' or n[0] in 'nopqt': M['PAROI'] = chaud(gris('paroi E', (.10,.095,.09), .4), 4.4, 6.9, 3.5)
    if n[0] in 'opqt': M['TUYERE'] = braise_fond('tuyere', *dict(oA=(5.72,6.55), oB=(5.66,6.45), oC=(5.86,6.26), oD=(5.60,6.25)).get('oA' if n[0] == 't' else n, (5.72,6.95)))
    NOMS[n]()
