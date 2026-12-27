# 55C : modele complet de cette arme (base + matieres + details). Bouche +X, haut +Z, cote visible -Y, environ 7 unites de long.
# blender -b --factory-startup --python arme.py -- dossier largeur echantillons vues     vues : hero,d1,d2,d3
import sys, os, time, traceback; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'commun'))
from textures import *
from textures import _ecrit, _face
from armes3d import *
import croc_modele
E = _ecrit

# ---- partie 1 : la bonbonne, renversee sur le dessus, goulot plante dans le corps
VAR = 'A'          # A couchee dessus, B pendue dessous, C sanglee au flanc, D au coeur de l'arme
POSES = dict(A=((3.30,0,.44),(-math.sin(math.radians(66)),0,math.cos(math.radians(66)))), B=((4.98,0,-.50),(.42,0,-.91)), C=((3.78,-.87,-.12),(-.97,0,.24)), D=((5.36,0,-.12),(-1,0,0)))
def poser(v):
    """Pied du goulot, direction du fond de la bouteille ; T0 garde la dechirure de l'osier cote visible."""
    global VAR, P0, D0, Q0, M0, T0
    VAR = v; P0 = Vector(POSES[v][0]); D0 = Vector(POSES[v][1]).normalized(); Q0 = D0.to_track_quat('X','Z'); M0 = Matrix.Translation(P0) @ Q0.to_matrix().to_4x4()
    T0 = pi if (Q0 @ Vector((0,1,0))).y > 0 else 0
poser('C')          # valide par l'utilisateur : sanglee au flanc (les autres poses restent dans arme-v2-silhouettes.py)
def sur(o): o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Q0; o.location = P0; return o
def pt(s_, r, t): return tuple(M0 @ Vector((s_, r*math.cos(t+T0), r*math.sin(t+T0))))      # t=0 : cote visible, t=pi/2 : dessus
VERRE_EXT = courbe([(.02,.12),(.16,.12),(.25,.16),(.35,.30),(.51,.44),(.73,.495),(1.03,.495),(1.23,.45),(1.36,.34),(1.42,.20),(1.39,.10),(1.36,.005)])
def liquide(prof, mat, niveau):
    """Volume interieur coupe a l'horizontale : le niveau reste plat meme si la bonbonne penche."""
    o = tour(prof, mat, n=72, nom='liquide bonbonne'); me = o.data; me.transform(M0); bm = bmesh.new(); bm.from_mesh(me)
    r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=(0,0,niveau), plane_no=(0,0,1), clear_outer=True)
    bmesh.ops.holes_fill(bm, edges=[e for e in r['geom_cut'] if isinstance(e, bmesh.types.BMEdge)], sides=0); bm.to_mesh(me); bm.free(); return o
def pas_egaux(q, d):
    q = [Vector(v) for v in q]; r = [q[0]]; reste = d
    for u, v in zip(q, q[1:]):
        L = (v-u).length; x = reste
        while x <= L: r.append(u.lerp(v, x/L)); x += d
        reste = x-L
    return r
def vannerie():
    """Vrais brins tresses un a un autour des montants, dechires du cote visible."""
    fil = pas_egaux(courbe([(.985,.520),(1.10,.516),(1.24,.475),(1.385,.36),(1.455,.21),(1.475,.03)]), .041); N = 26
    for k, (s_, r) in enumerate(fil):
        n = N if r > .30 else 14 if r > .12 else 8; troue = k in (1,2,3,4); t0, t1 = 0, 2*pi
        if troue: t0 = .62-.07*k+random.uniform(-.05,.05); t1 = 2*pi-.30+.05*k+random.uniform(-.05,.05)
        m = max(6, int(n*(t1-t0)/(2*pi))); q = []
        for i in range(m+(1 if troue else 0)):
            t = t0+(t1-t0)*i/m; e = .020*(1 if (i+k)%2 else -1)
            if troue and i in (0,m): e = random.uniform(.03,.10)
            q.append(pt(s_+random.uniform(-.004,.004), r+e, t))
        cable(q, .0215, M['BRIN'], nom='brin', cyc=not troue, res=6)
    for i in range(N): t = 2*pi*i/N; cable([pt(a_, b_, t) for a_, b_ in fil[::3]], .0165, M['BRIN'], nom='montant', res=6)
    for ph in (0, 2*pi/3, 4*pi/3): cable([pt(.955+.030*math.sin(13*2*pi*i/104+ph), .532+.030*math.cos(13*2*pi*i/104+ph), 2*pi*i/104) for i in range(104)], .024, M['BRIN'], nom='bord tresse', cyc=True, res=4)
# ---- partie 2 : l'acide. A trouble et depot, B fermentation, C vipere, D verre fele
ACIDE = 'C'          # l'utilisateur veut le serpent, facon bouteilles de vin de serpent
SERPENT = 'D'          # A cobra dresse, B plaque au verre, C bocal bourre, D vipere et racines (VALIDE)
TEINTE = dict(A=(.20,.85,.04), B=(.55,.80,.03), C=(.30,.78,.04), D=(.10,1.,.08))          # couleur de la lueur
def rin(s_):
    '''Rayon interieur de la bouteille a la longueur s_.'''
    q = [v for v in VERRE_EXT if v[0] <= 1.42]
    for (a0,b0),(a1,b1) in zip(q, q[1:]):
        if a0 <= s_ <= a1 and a1 > a0: return b0+(b1-b0)*(s_-a0)/(a1-a0)-.028
    return .01
def mat_liquide(nom, absorbe, dens, lueur, force):
    '''Liquide transparent : la lueur s'accumule avec l'epaisseur, donc coeur clair et bords sombres.'''
    g = G(nom); q = g.p.inputs; q['Base Color'].default_value = (1,1,1,1); q['Roughness'].default_value = .02; q['Transmission Weight'].default_value = 1; q['IOR'].default_value = 1.18
    a = g.n('ShaderNodeVolumeAbsorption'); a.inputs['Color'].default_value = (*absorbe,1); a.inputs['Density'].default_value = dens
    e = g.n('ShaderNodeEmission'); e.inputs['Color'].default_value = (*lueur,1); e.inputs['Strength'].default_value = force
    ad = g.n('ShaderNodeAddShader'); g.l(a.outputs[0], ad.inputs[0]); g.l(e.outputs[0], ad.inputs[1])
    g.l(ad.outputs[0], next(n for n in g.t.nodes if n.type == 'OUTPUT_MATERIAL').inputs['Volume']); return g.m
def coeur(col, force, s_=.72, R=.30, dz=-.04):
    g = G('coeur'); e = g.n('ShaderNodeEmission'); e.inputs['Color'].default_value = (*col,1); e.inputs['Strength'].default_value = force*.36; o = next(n for n in g.t.nodes if n.type == 'OUTPUT_MATERIAL')
    for k in list(o.inputs['Surface'].links): g.t.links.remove(k)
    g.l(e.outputs[0], o.inputs['Volume']); c = P0+D0*s_+Vector((0,0,dz))
    for q in (1.15,1,.86,.72,.58,.44): sphere(R*q, c, g.m, (1.35,.9,.85), nom='coeur')
def verre_teinte(nom, col, rug=.03):
    g = G(nom); q = g.p.inputs; q['Base Color'].default_value = (*col,1); q['Transmission Weight'].default_value = 1; q['IOR'].default_value = 1.14; q['Coat Weight'].default_value = .22; q['Coat Roughness'].default_value = .06
    q['Roughness'].default_value = rug; g.relief(g.bruit(3.2,3,.5), .10, .05); return g.m          # verre souffle : surface un peu irreguliere
def mat_bulle():
    g = G('bulle'); q = g.p.inputs; q['Base Color'].default_value = (1,1,1,1); q['Roughness'].default_value = .0; q['Transmission Weight'].default_value = 1; q['IOR'].default_value = .78; return g.m
def mat_mousse(col):          # fine, un peu translucide
    g = G('mousse'); q = g.p.inputs; g.l(g.mel(g.rampe(g.bruit(9,6), .35, .65), x_(col,.45), col), q['Base Color']); q['Roughness'].default_value = .22; q['Subsurface Weight'].default_value = .5; q['Subsurface Radius'].default_value = (.03,.05,.01)
    q['Coat Weight'].default_value = .8; q['Emission Color'].default_value = (*col,1); q['Emission Strength'].default_value = .10; return g.m
def billes(liste, mat, nom, sub=2):
    if not liste: return
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1); mo = [tuple(v.co) for v in bm.verts]; fa = [tuple(v.index for v in f.verts) for f in bm.faces]; bm.free(); n = len(mo)
    me = bpy.data.meshes.new(nom); me.from_pydata([(c[0]+x*r_, c[1]+y*r_, c[2]+z*r_) for c, r_ in liste for x, y, z in mo], [], [tuple(k*n+a for a in f) for k in range(len(liste)) for f in fa])
    o = bpy.data.objects.new(nom, me); bpy.context.scene.collection.objects.link(o); me.materials.append(mat); me.polygons.foreach_set('use_smooth', [True]*len(me.polygons)); return o
def ligne_eau(niv, n=260, ds=.0):
    '''Points de la paroi au ras du liquide.'''
    r_ = []
    for k in range(n):
        t = random.uniform(-pi, pi); avant = None
        for j in range(120):
            s_ = .27+j*.0092; z = Vector(pt(s_, rin(s_), t)).z-niv
            if avant is not None and avant*z <= 0: r_.append((s_, t))
            avant = z
    return r_
def dans(p_, m=.06):
    '''Garde un point a l'interieur du verre, avec une marge.'''
    l = M0.inverted() @ Vector(p_); x = min(1.34, max(.30, l.x)); R = max(.02, rin(x)-m); q = math.hypot(l.y, l.z); k = min(1, R/max(q,1e-6)); return M0 @ Vector((x, l.y*k, l.z*k))
def corps(ctl, larg, dorsal, mat, nom='serpent', pas=.012, n=26):
    '''Corps le long d'une courbe. larg(u, d) = (demi-largeur, demi-hauteur), d = distance a la tete ; dorsal(u, c) = direction du dos.'''
    q = pas_egaux(courbe([tuple(v) for v in ctl], 12), pas); N = len(q); bm = bmesh.new(); lay = bm.verts.layers.float_vector.new('peau'); an = []; prec = None
    for i, c in enumerate(q):
        T = (q[min(i+1,N-1)]-q[max(i-1,0)]).normalized(); u = i/(N-1); d_ = (N-1-i)*pas; d = Vector(dorsal(u, c)); d = d-T*d.dot(T)
        if d.length < .15 and prec: d = prec-T*prec.dot(T)
        d.normalize(); prec = d; b = T.cross(d); w, h = larg(u, d_); A = []
        for k in range(n):
            t = 2*pi*k/n; v = bm.verts.new(c+d*h*math.cos(t)+b*w*math.sin(t)); v[lay] = (i*pas, (t if t < pi else t-2*pi), d_); A.append(v)
        an.append(A)
    for A, B in zip(an, an[1:]):
        for k in range(n): bm.faces.new((A[k], A[(k+1)%n], B[(k+1)%n], B[k]))
    bm.faces.new(an[0]); bm.faces.new(an[-1]); return depuis_bm(bm, nom, mat)
def mat_serpent(nom, clair, sombre, ventre, motif='zigzag', ec=46., lueur=.10):
    '''Ecailles, motif du dos et plaques du ventre, lus sur les attributs du corps.'''
    g = G(nom); at = g.n('ShaderNodeAttribute'); at.attribute_name = 'peau'; sp = g.n('ShaderNodeSeparateXYZ'); g.l(at.outputs['Vector'], sp.inputs[0])
    def m(o, a, b=None):
        q = g.n('ShaderNodeMath', operation=o)
        for i, v in enumerate((a,b)):
            if v is None: continue
            if isinstance(v,(int,float)): q.inputs[i].default_value = v
            else: g.l(v, q.inputs[i])
        return q.outputs[0]
    lo, ph, dt = sp.outputs; ap = m('ABSOLUTE', ph)
    if motif == 'zigzag': bande = g.rampe(m('ABSOLUTE', m('SUBTRACT', ph, m('MULTIPLY', m('SUBTRACT', m('PINGPONG', lo, .085), .0425), 14.))), .26, .36)
    elif motif == 'anneaux': bande = g.rampe(m('PINGPONG', lo, .075), .026, .034)
    elif motif == 'losanges': bande = g.rampe(m('ABSOLUTE', m('SUBTRACT', m('ADD', m('MULTIPLY', ap, .055), m('PINGPONG', lo, .07)), .055)), .014, .024)
    else: bande = g.rampe(g.bruit(9,6,.7), .42, .58)
    cx = g.n('ShaderNodeCombineXYZ'); g.l(m('MULTIPLY', lo, ec), cx.inputs[0]); g.l(m('MULTIPLY', ph, 4.6), cx.inputs[1]); v = g.n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 1.; g.l(cx.outputs[0], v.inputs['Vector']); e = v.outputs['Distance']
    c = g.mel(bande, sombre, clair); c = g.mel(g.op('MULTIPLY', g.rampe(e, .38, .80), .85), c, x_(sombre,.6))
    pl = g.rampe(m('PINGPONG', lo, .0165), .0006, .0030); gorge = g.op('MULTIPLY', g.rampe(m('ABSOLUTE', m('SUBTRACT', dt, .255)), .014, .022), g.rampe(m('ABSOLUTE', m('SUBTRACT', dt, .185)), .007, .013)) if motif == 'cobra' else cst(g, 1)
    ve = g.mel(g.op('MULTIPLY', pl, g.op('ADD', g.op('MULTIPLY', gorge, .88), .12)), x_(sombre,.8), ventre); masque = g.rampe(ap, 1.85, 2.05); c = g.mel(masque, c, ve)
    h = g.mel(masque, (1,1,1), (0,0,0)); rel = g.op('ADD', g.op('MULTIPLY', g.op('SUBTRACT', 1., e), h), g.op('MULTIPLY', pl, masque))
    g.l(c, g.p.inputs['Base Color']); g.l(c, g.p.inputs['Emission Color']); g.p.inputs['Emission Strength'].default_value = lueur; g.p.inputs['Roughness'].default_value = .30; g.p.inputs['Coat Weight'].default_value = .4; g.relief(rel, .8, .018); return g.m
def tete(pos, av, haut, ech, mat, ouverte=0, cobra=False, oeil=(.75,.85,.05), metal=None):
    '''Vraie tete : crane, machoire, yeux a pupille, et si la gueule est ouverte crochets, langue et palais.'''
    X = Vector(av).normalized(); Z = Vector(haut); Z = (Z-X*Z.dot(X)).normalized(); Y = Z.cross(X); pos = Vector(pos); K = .74 if cobra else 1.
    P = lambda x, y, z: pos+(X*x+Y*y+Z*z)*ech
    def coque(sec, rot, nom, n=30):
        bm = bmesh.new(); lay = bm.verts.layers.float_vector.new('peau'); an = []; ca, sa = math.cos(rot), math.sin(rot)
        for x, w, t, b, zc in sec:
            A = []
            for k in range(n):
                a = 2*pi*k/n; ct, st = math.cos(a), math.sin(a); y = w*K*(abs(st)**.85)*(1 if st >= 0 else -1); z = zc+(t if ct > 0 else b)*(abs(ct)**.9)*(1 if ct >= 0 else -1); v = bm.verts.new(P(x*ca+z*sa, y, -x*sa+z*ca)); v[lay] = (x*ech*1.0+.0, (a if a < pi else a-2*pi)*.62, 9.); A.append(v)
            an.append(A)
        for A, B in zip(an, an[1:]):
            for k in range(n): bm.faces.new((A[k], A[(k+1)%n], B[(k+1)%n], B[k]))
        bm.faces.new(an[0]); bm.faces.new(an[-1]); return depuis_bm(bm, nom, mat)
    coque([(-.22,.17,.15,.13,0),(-.08,.24,.18,.12,0),(.06,.325,.20,.10,0),(.20,.345,.215,.08,0),(.36,.315,.225,.07,0),(.50,.265,.225,.06,0),(.64,.225,.195,.05,0),(.80,.180,.150,.05,0),(.92,.130,.105,.045,0),(.985,.075,.060,.035,0),(1.0,.02,.02,.012,0)], -ouverte*.45, 'tete')
    coque([(-.12,.18,.05,.10,-.08),(.05,.29,.04,.085,-.09),(.22,.315,.03,.080,-.095),(.42,.27,.025,.070,-.095),(.62,.205,.02,.060,-.09),(.80,.150,.02,.050,-.085),(.91,.085,.018,.035,-.08),(.95,.02,.01,.01,-.08)], ouverte*.75, 'machoire')
    a = -ouverte*.45; R = lambda x, y, z, q=a: P(x*math.cos(q)+z*math.sin(q), y, -x*math.sin(q)+z*math.cos(q)); iris = simple('iris', x_(oeil,.8), .12, 0, oeil if not metal else VERT, .45 if not metal else 1.1)
    for q in (-1,1):
        c = R(.53, q*.225*K, .115); n_ = (Y*q*.86+Z*(math.cos(a)*.42)+X*.30).normalized(); rr = (.057 if not metal else .050)*ech; sphere(rr, c, iris, nom='oeil'); pu = sphere(rr, c, M['VIDE'], (1.05,.55,.55) if cobra else (1.05,.17,.92), nom='pupille'); f = X-n_*X.dot(n_); f.normalize(); u_ = n_.cross(f)
        pu.rotation_mode = 'QUATERNION'; pu.rotation_quaternion = Matrix((n_, f, u_)).transposed().to_quaternion()
        cable([R(.40,q*.225*K,.185),R(.53,q*.255*K,.185),R(.66,q*.215*K,.150)], (.026 if not metal else .050)*ech, mat, [.6,1.2,.5], 'arcade'); sphere(.016*ech, R(.95,q*.065*K,.055), M['VIDE'], nom='narine')
    if ouverte:
        ch = simple('chair', (.50,.20,.17), .22, 0, (.50,.20,.17), .05); go = simple('gorge', (.05,.008,.008), .3); iv = simple('ivoire', (.85,.80,.62), .2); b = ouverte*.75; cb = ch
        if metal: ch, cb, go, iv = metal
        for zz, q in ((-.065,a),(-.075 if not metal else -.060,b)):
            o = sphere(.24*ech, R(.44,0,zz,q), ch if q == a else cb, (1.55,.80*K,.20), nom='palais'); d = (R(1,0,0,q)-R(0,0,0,q)).normalized(); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Matrix((d, Y, d.cross(Y))).transposed().to_quaternion()
        sphere(.17*ech, P(.10,0,-.10) if not metal else P(.05,0,-.08), go, (1.,1.05*K,.95) if not metal else (.55,1.25,.95), nom='gorge')
        for q in (-1,1): cable([R(.18,q*.10*K,.0,b),R(.45,q*.085*K,-.02,b),R(.78,q*.03*K,-.045,b)], .022*ech, ch, [1,.9,.4], 'gencive')
        for q in (-1,1):
            cable([R(.80,q*.115*K,-.02),R(.84,q*.115*K,-.15),R(.78,q*.110*K,-.33)], .030*ech, iv, [1.25,.85,.08], 'crochet'); cable([R(.80,q*.105*K,-.06,b),R(.81,q*.10*K,.03,b)], .016*ech, iv, [1,.1], 'dent bas')
            if not metal: cable([P(.25,0,-.20),P(.75,0,-.24),P(1.02,q*.02,-.20),P(1.22,q*.10,-.10)], .014*ech, M['VIDE'], [1.3,1.1,.8,.25], 'langue')
REGARD = dict(A=(.78,(.66,-.72,.16)), B=(.44,(.42,-.88,.10)), C=(.72,(.80,-.58,.18)), D=(.70,(.42,-.88,.30)))          # hauteur de la vipere dans la bouteille et direction de sa tete : vers le joueur
def serpents():
    '''Quatre mises en bouteille, d'apres les vraies bouteilles de vin de serpent.'''
    C = P0+D0*REGARD[PLACE][0]; fx = lambda x, y, z: Vector((x, y, z))
    if SERPENT == 'A':          # cobra dresse, capuchon ouvert, ventre au verre, anneaux au fond
        m = mat_serpent('cobra', (.40,.34,.17), (.035,.026,.012), (.80,.70,.38), 'cobra', lueur=.12); q = []
        for k in range(30): a = 2*pi*2.7*k/29-1.2; q.append(dans(C+Vector((.31*math.cos(a), .30*math.sin(a), -.40+.26*k/29)), .070))
        q += [dans(C+Vector(v), .06) for v in ((.26,.16,-.12),(.16,.20,-.06),(.06,.15,-.06),(.04,.04,-.06),(.04,-.08,-.02),(.05,-.14,.07),(.06,-.17,.16),(.06,-.21,.22))]
        def l_(u, d): w = min(1, .12+(u/.25)**.8)*.062; k = max(0, math.sin(pi*min(1,max(0,(d-.03)/.40))))**.72; e = max(0,1-d/.10); return (max(w*(1-.35*e), .205*k) if d < .43 else w, (w*(1-k)+.032*k)*(1-.25*e))
        corps(q, l_, lambda u, c: (0,.25+1.2*max(0,(c.z-C.z+.20)*5),max(.0,1-(c.z-C.z+.22)*8)), m); tete(q[-1]+Vector((0,-.015,.015)), (.10,-.92,-.26), (0,-.2,1), .262, m, .28, True)
    if SERPENT == 'B':          # gros corps plaque contre le verre, dans un liquide presque noir
        m = mat_serpent('vipere', (.62,.50,.20), (.030,.018,.008), (.70,.60,.34), 'losanges', 40., .08); q = [Vector(pt(1.24-.50*k/39, rin(1.24-.50*k/39)-.100, -.30-2*pi*2.*(1-k/39))) for k in range(40)]
        corps(q, lambda u, d: ((lambda w: (w, w*.92))(min(1,.12+(u/.3)**.8)*.088*(1-.38*max(0,1-d/.16)))), lambda u, c: Vector(c)-(P0+D0*(Vector(c)-P0).dot(D0)), m)
        h = Vector(pt(.735, rin(.735)-.085, -.28)); sortie = (Vector(pt(.735, .4, .05))-(P0+D0*.735)).normalized(); av = (Vector(pt(.70, rin(.70)-.085, .50))-h).normalized(); tete(h, av, sortie, .40, m)
    if SERPENT == 'C':          # bocal bourre : plusieurs especes empilees
        ms = [mat_serpent('empile %d'%k, *c) for k, c in enumerate((((.62,.55,.34),(.03,.02,.012),(.75,.68,.45),'anneaux'),((.34,.36,.20),(.02,.022,.012),(.62,.60,.38),'zigzag'),((.60,.44,.16),(.05,.022,.01),(.72,.60,.34),'losanges'),((.50,.50,.40),(.10,.10,.07),(.70,.68,.50),'uni')))]
        for k in range(10):
            z = -.425+k*.053; e = .036+.007*((k*7)%3); dec = k*2.1; m = ms[(k*3+k//3)%4]; pts = []
            for i in range(23): a = 2*pi*1.12*i/22+dec; pts.append(dans(C+Vector((.10+.62*math.cos(a), .60*math.sin(a), z+.030*math.sin(2*a+k)+.05*(i/22-.5))), e+.012))
            corps(pts, lambda u, d, e=e: (e*min(1,.35+3*min(u,1-u)),)*2, lambda u, c: Vector(c)-C+Vector((0,0,.3)), m, 'empile')
        m = ms[1]; q = [dans(C+Vector(v), .07) for v in ((.34,.12,.06),(.24,.22,.16),(.06,.18,.24),(-.02,.06,.24),(.0,-.06,.19),(.02,-.13,.15))]
        corps(q, lambda u, d: (.055,.050), lambda u, c: (0,.3,1), m, 'cou'); tete(q[-1], (.30,-.90,-.22), (0,-.2,1), .33, m, .30); tete(dans(C+Vector((.12,-.27,-.12)), .10), (.80,-.55,.05), (0,-.35,1), .20, ms[2])
    if SERPENT == 'D':          # vipere qui frappe, racines et baies
        m = mat_serpent('vipere', (.60,.55,.36), (.028,.020,.012), (.68,.62,.42), 'zigzag', 46., .17); q = []
        for k in range(30): a = 2*pi*2.6*k/29+.4; q.append(dans(C+Vector((.33*math.cos(a), .31*math.sin(a), -.40+.24*k/29)), .075))
        q += [dans(C+Vector(v), .07) for v in ((-.06,.28,-.06),(.08,.24,.06),(.14,.16,.17),(.10,.08,.21),(.03,.0,.16),(-.03,-.05,.10))]
        corps(q, lambda u, d: ((lambda w: (w, w))(min(1,.12+(u/.3)**.8)*.066*(1-.30*max(0,1-d/.14)))), lambda u, c: (0,.15,1), m); tete(q[-1], REGARD[PLACE][1], (0,.1,1), .46, m, .80)
        ra = simple('racine', (.52,.42,.22), .6, 0, (.52,.42,.22), .06)
        for k in range(16):
            x, y = random.uniform(-.34,.40), random.uniform(.0,.34); z0 = random.uniform(.12,.34); L_ = random.uniform(.25,.65); q = [dans(C+Vector((x+.07*math.sin(i*1.4+k)*i/5, y+.05*math.cos(i*1.7+k), z0-L_*i/6)), .02) for i in range(7)]; cable([tuple(v) for v in q], random.uniform(.007,.020), ra, [1.3,1.1,.9,.7,.5,.3,.12], 'racine')
            for h_ in range(3): b_ = q[random.randint(1,5)]; cable([tuple(b_), tuple(dans(b_+Vector((random.uniform(-.1,.1),random.uniform(-.09,.05),-.05)),.02)), tuple(dans(b_+Vector((random.uniform(-.16,.16),random.uniform(-.12,.05),-.15)),.02))], .0045, ra, [1,.7,.2], 'radicelle')
        ba = simple('baie', (.45,.02,.015), .22, 0, (.45,.02,.015), .12)
        for _ in range(13): sphere(random.uniform(.017,.026), dans(C+Vector((random.uniform(-.36,.36), random.uniform(-.44,-.05), random.uniform(-.42,-.20))), .03), ba, (1,1,1.25), nom='baie')
def mat_fele(I):
    '''Verre presque noir : la lumiere ne sort que par la felure, plus vive pres de l'impact.'''
    g = G('verre fele'); d = g.n('ShaderNodeVectorMath', operation='DISTANCE'); g.l(g.pos.outputs['Position'], d.inputs[0]); d.inputs[1].default_value = I; dist = d.outputs['Value']
    nz = g.n('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 5; g.l(g.pos.outputs['Position'], nz.inputs['Vector']); mx = g.n('ShaderNodeVectorMath', operation='MULTIPLY_ADD'); g.l(nz.outputs[1], mx.inputs[0]); mx.inputs[1].default_value = (.12,.12,.12); g.l(g.pos.outputs['Position'], mx.inputs[2])
    def bords(e):
        v = g.n('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = e; g.l(mx.outputs[0], v.inputs['Vector']); return v.outputs['Distance']
    gros, fin = bords(2.3), bords(7.5); m1 = g.rampe(dist, .20, .72, 1, 0); m2 = g.rampe(dist, .05, .20, 1, 0)
    f1 = g.op('MULTIPLY', g.rampe(gros, .002, .013, 1, 0), m1); f2 = g.op('MULTIPLY', g.rampe(fin, .004, .035, 1, 0), m2); f = g.op('MAXIMUM', f1, f2)
    halo = g.op('MULTIPLY', g.op('MAXIMUM', g.op('MULTIPLY', g.rampe(gros, .0, .09, 1, 0), m1), g.op('MULTIPLY', g.rampe(fin, 0, .22, 1, 0), m2)), .05)
    g.p.inputs['Base Color'].default_value = (.006,.012,.007,1); g.p.inputs['Roughness'].default_value = .07; g.p.inputs['Coat Weight'].default_value = 1; g.l(g.mel(f, (.04,.9,.05), (.55,1.,.25)), g.p.inputs['Emission Color'])
    k = g.n('ShaderNodeMath', operation='MULTIPLY'); g.l(g.op('ADD', f, halo), k.inputs[0]); k.inputs[1].default_value = 3.6; g.l(k.outputs[0], g.p.inputs['Emission Strength']); g.relief(g.op('SUBTRACT', 1., f), .5, .02); return g.m
def contenu(L, niv):
    '''Verre, liquide et ce qui vit dedans, selon le choix.'''
    dedans = lambda e=0: [(a_+(.02 if a_ < .7 else -.02), max(.004, b_-.028-e)) for a_, b_ in VERRE_EXT]
    if ACIDE == 'D':
        I = pt(.60,.475,.12); sur(tour(VERRE_EXT, mat_fele(I), n=96, nom='verre bonbonne'))
        for s_, t, a in ((.44,.38,.9),(.50,-.28,-.7),(.70,.42,.2),(.72,-.10,1.2),(.60,-.52,.3),(.42,.02,1.5),(.62,.80,-.5)):          # agrafes de faiencier
            ds, dt = .062*math.cos(a), .062*math.sin(a)/rin(s_); q = [(s_-ds,t-dt,.018),(s_-ds,t-dt,.040),(s_,t,.046),(s_+ds,t+dt,.040),(s_+ds,t+dt,.018)]
            cable([pt(x, rin(x)+e, y) for x, y, e in q], .0125, M['LAITON'], nom='agrafe', res=6); [sphere(.021, pt(x, rin(x)+.030, y), M['LAITON'], nom='tete agrafe') for x, y, e in (q[0],q[-1])]
        for s_, t0, t1 in ((.60,.02,-1.05),(.70,-.10,-.75)):
            q = [pt(s_+.012*math.sin(i*2.), rin(s_)+.036, t0+(t1-t0)*i/7) for i in range(8)]; cable(q, .008, M['GOUTTE'], [.5,.7,.6,.7,.6,.7,1.0,2.2], 'coulure')
        return
    teinte = dict(A=(.62,.80,.58), B=(.70,.76,.45), C=(.74,.84,.62))[ACIDE]; sur(tour(VERRE_EXT, verre_teinte('verre souffle', teinte), n=96, nom='verre bonbonne')); liquide(dedans(), L, niv); bulle = mat_bulle(); l_ = []
    for _ in range(dict(A=170,B=420,C=60)[ACIDE]):
        s_ = random.uniform(.30,.98); t = random.gauss(.0,.65); c = Vector(pt(s_, rin(s_)-random.uniform(.012,.10), t))
        if c.z < niv-.02: l_.append((c, random.choice((.005,.007,.009,.013,.018 if ACIDE != 'C' else .009))))
    billes(l_, bulle, 'bulles')
    bord = ligne_eau(niv); billes([(Vector(pt(s_, rin(s_)-.014, t))+Vector((0,0,random.uniform(-.006,.006))), random.uniform(.006,.015)) for s_, t in bord], bulle, 'collier de bulles')
    coeur(*dict(A=((.38,1.,.06),1.05), B=((.75,.95,.05),.9), C=dict(A=((.72,.88,.10),.55), B=((.42,.95,.06),1.0), C=((.60,.85,.10),.35), D=((.45,.95,.10),.60))[SERPENT])[ACIDE], *((.72,.24) if ACIDE == 'C' else ()))
    if ACIDE == 'A':          # depot sombre au point bas
        g = G('lie'); q = g.p.inputs; g.l(g.mel(g.rampe(g.bruit(14,8,.7), .35, .65), (.010,.016,.004), (.075,.095,.018)), q['Base Color']); q['Roughness'].default_value = .85; g.relief(g.bruit(20,8,.7), .9, .05)
        liquide(dedans(.006), g.m, -.27); fond = [Vector(pt(random.uniform(.38,.85), 0, 0)) for _ in range(1)]; l_ = []
        for _ in range(2600):
            s_ = random.uniform(.34,1.0); t = random.uniform(-2.6,-.4); c = Vector(pt(s_, (rin(s_)-.012)*random.uniform(.55,1), t))
            if -.45 < c.z < -.245+.05*math.sin(c.x*7)*random.random(): l_.append((c, random.uniform(.010,.026)))
        billes(l_, g.m, 'grains de lie', 1); billes([(Vector(pt(random.uniform(.34,.95), random.uniform(.15,.42), random.gauss(-.3,.6))), random.uniform(.002,.005)) for _ in range(130)], g.m, 'particules', 1)
    if ACIDE == 'B':          # chapeau de mousse + debordement au goulot
        mou = mat_mousse((.66,.70,.30)); l_ = []
        for _ in range(9000):
            s_ = random.uniform(.36,1.0); t = random.uniform(-pi,pi); R = rin(s_)-.02; c = Vector(pt(s_, R*math.sqrt(random.random()), t)); h = c.z-niv; e = .10+.05*math.sin(c.x*9)
            if -.05 < h < e: l_.append((c, random.choice((.008,.010,.012,.015,.019,.027))*(1-.35*max(0,h)/e)))
        billes(l_, mou, 'mousse'); l_ = []
        for k in range(700): t = random.gauss(-.5,.7); a_ = random.gauss(.315,.018); l_.append((Vector(pt(a_, .20+random.uniform(0,.055), t)), random.uniform(.006,.017)))
        for t, h in ((-.2,.34),(-.75,.22),(-1.2,.42),(.25,.16)):
            b_ = Vector(pt(.30,.235,t))
            for k in range(int(h/.0022)): u = k*.0022/h; e = .026-.017*u; l_.append((b_+Vector((random.uniform(-e,e)+.012*math.sin(k*.05), random.uniform(-e,e*.4), -k*.0022)), random.uniform(.005,.013)))
            l_ += [(b_+Vector((random.gauss(0,.010),random.gauss(-.004,.008),-h-random.uniform(0,.03))), random.uniform(.006,.014)) for _ in range(40)]
        billes(l_, mou, 'debordement')
    if ACIDE == 'C': serpents()
def bonbonne(L):
    contenu(L, (P0+D0*.85).z+dict(A=.10,B=.02,C=.33,D=.10)[ACIDE]); vannerie()
    for t in (1.02,-.72,2.3,3.4,4.5): cable([pt(a_, b_, t) for a_, b_ in ((.22,.18),(.35,.335),(.52,.475),(.74,.526),(.91,.533))], .023, M['NOIR'], nom='arceau')
    sur(tore(.478, .022, M['NOIR'], (0,0,0))).location = P0+D0*.52
    sur(tour([(.86,.522),(.87,.543),(.91,.550),(.92,.543),(.92,.522)], M['NOIR'], n=72, ferme=True, nom='cercle'))
    # culot : bride en fonte, entonnoir de laiton, robinet de tonneau
    sur(tour([(-.04,.27),(.05,.27),(.07,.25)], M['NOIR'], nom='bride'))
    for k in range(8): t = 2*pi*k/8+.2; b_ = tour([(.05,.032),(.085,.032),(.095,.026)], M['VIF'], n=6, nom='boulon'); sur(b_); b_.location = Vector(pt(0,.235,t))
    sur(tour([(.04,.20),(.09,.20),(.20,.165),(.215,.195),(.255,.195),(.265,.17)], M['LAITON'], nom='entonnoir'))
    sur(tour([(.25,.16),(.26,.20),(.295,.21),(.315,.18)], M['CIRE'], nom='cire'))
    for t, h in ((-.5,.07),(.15,.11),(-1.0,.08)): v = Vector(pt(.27,.20,t)); cable([v+Vector((0,-.008,.02)), v+Vector((.01,-.018,-h*.5)), v+Vector((.015,-.012,-h))], .021, M['CIRE'], [1,.8,1.3], 'coulure de cire')
    if VAR == 'A':
        profil([(3.02,.08),(3.85,.08),(3.85,.44),(3.62,.60),(3.40,.66),(3.33,.62),(3.18,.28),(3.06,.20)], .50, M['NOIR'], 'coude', bev=.045); rivets((3.16,.13),(3.76,.13),5,-.252)
        tour([(.20,.06),(.34,.06),(.36,.085),(.42,.085),(.44,.05)], M['LAITON'], (3.56,0,.38), 'Y', nom='robinet'); boite((3.56,-.47,.38), (.30,.045,.05), M['LAITON'], .018, (0,-.5,0), 'papillon')
        tuyau([(3.70,0,.50),(3.84,0,.64),(3.98,0,.60),(4.04,0,.40)], .05, 'CUIVRE')
        # selle : la bonbonne repose sur le corps
        for y in (-.22,.22): profil([(2.22,.19),(2.92,.19),(2.84,.30),(2.62,.40),(2.40,.48),(2.28,.44)], .07, M['NOIR'], 'selle', y=y, bev=.015); [boulon(x,y-.04 if y<0 else y+.04,.27,.028) for x in (2.36,2.74)]
    if VAR == 'B':
        profil([(4.70,-.30),(5.72,-.30),(5.55,-.42),(5.30,-.42),(4.78,-.64),(4.70,-.56)], .52, M['NOIR'], 'coude', bev=.045); cable([pt(.77,.55,-pi/2 if T0 else pi/2),(5.98,0,-.70),(6.0,0,-.30)], .045, M['NOIR'], nom='bequille'); boite((6.0,0,-.32),(.26,.30,.09), M['NOIR'], .02)
        tuyau([(5.0,-.24,-.42),(5.0,-.52,-.50),(4.92,-.60,-.30),(4.78,-.52,-.12)], .05, 'CUIVRE')
    if VAR == 'C':
        boite((3.78,-.62,-.12),(.30,.66,.46), M['NOIR'], .05, nom='coude'); ecrous([(3.69,.03),(3.87,.03),(3.69,-.27),(3.87,-.27)], -.95, .03)
        for x in (2.62,3.10): boite((x,-.44,-.42),(.12,.34,.10), M['NOIR'], .02, nom='console'); boite((x,-.40,.18),(.12,.22,.10), M['NOIR'], .02, nom='console')
        tuyau([(3.92,-.80,-.02),(4.02,-.92,.14),(3.96,-.62,.24),(3.88,-.36,.12)], .05, 'CUIVRE')
    if VAR == 'D':
        for x in (3.80,5.32): tour([(x,.60),(x+.02,.64),(x+.08,.64),(x+.10,.60),(x+.10,.30),(x,.30)], M['NOIR'], (0,0,-.12), ferme=True, n=72, nom='flasque')
        barres(3.86,5.38,.605,6,z=-.12,e=.036,a0=.62); [boite((3.98+k*.33,-.61*math.cos(.10),-.06),(.02,.02,.02), M['NOIR'], 0) for k in range(0)]

# ---- partie 3 : la bouche. A vipere de bronze, B bronze ronge, C lance a sulfater, D tesson
BOUCHE = 'A'          # VALIDE : vipere de bronze
ZB = .06          # hauteur de l'axe du canon
def reprendre(m):
    '''Rouvre une matiere deja faite pour y ajouter des noeuds.'''
    g = G.__new__(G); g.m = m; g.t = m.node_tree; g.p = next(n for n in g.t.nodes if n.type == 'BSDF_PRINCIPLED'); g.pos = g.n('ShaderNodeNewGeometry'); return g
VERT = (.15,.74,.012)
def mat_acide(nom='acide liquide', force=.22, k=1.):
    g = G(nom); q = g.p.inputs; t = g.bruit(6,5,.6); c = g.mel(g.rampe(t, .35, .65), x_((.10,.42,.01),k), x_((.34,.86,.05),k)); g.l(c, q['Base Color']); g.l(c, q['Emission Color']); q['Emission Strength'].default_value = force
    q['Transmission Weight'].default_value = .70; q['IOR'].default_value = 1.38; q['Roughness'].default_value = .04; q['Coat Weight'].default_value = .6; q['Coat Roughness'].default_value = .02; return g.m
def mat_lueur(nom, x0, x1, f0, f1):
    '''Lueur qui s'eteint le long du canon : vive au fond, sombre vers la sortie.'''
    g = G(nom); t = g.bruit(4,7,.65); c = g.mel(g.rampe(t, .35, .65), (.03,.20,.004), VERT); g.l(c, g.p.inputs['Base Color']); g.l(c, g.p.inputs['Emission Color']); g.l(g.rampe(axe(g,0), x0, x1, f0, f1), g.p.inputs['Emission Strength']); g.p.inputs['Roughness'].default_value = .12; g.p.inputs['Coat Weight'].default_value = .8; return g.m
def lampe(x, z, e, ray=.10):
    l = bpy.data.lights.new('lueur', 'POINT'); l.color = (.30,1.,.06); l.energy = e; l.shadow_soft_size = ray; o = bpy.data.objects.new('lueur', l); bpy.context.scene.collection.objects.link(o); o.location = (x,0,z); o.visible_camera = False; return o
def goutte(x, y, z, h, e=1.):
    o = tour(courbe([(-.02,.030*e),(h*.25,.017*e),(h*.7,.014*e),(h*.9,.030*e),(h,.042*e),(h+.045*e,.032*e),(h+.065*e,.004)]), M['GOUTTE'], (x,y,z), n=18, nom='goutte'); o.rotation_euler = (0,pi/2,0); return o
def mat_bronze_ecailles(ec=9., tr=4.6):
    g = G('bronze ecailles'); at = g.n('ShaderNodeAttribute'); at.attribute_name = 'peau'; k = g.n('ShaderNodeVectorMath', operation='MULTIPLY'); g.l(at.outputs['Vector'], k.inputs[0]); k.inputs[1].default_value = (ec,tr,0)
    v = g.n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 1.; g.l(k.outputs[0], v.inputs['Vector']); e = v.outputs['Distance']; t = g.bruit(3.5,8,.7)
    c = g.mel(g.rampe(t, .38, .62), (.42,.23,.075), (.16,.080,.028)); vert = g.op('MULTIPLY', g.op('MAXIMUM', g.rampe(e, .42, .72), g.rampe(g.bruit(2.6,10,.7), .56, .66)), g.rampe(g.bruit(5,8,.7), .40, .56))
    c = g.mel(vert, c, g.mel(g.rampe(g.bruit(30), .4, .6), (.09,.34,.26), (.05,.17,.13))); g.l(c, g.p.inputs['Base Color']); g.l(g.op('SUBTRACT', 1., vert), g.p.inputs['Metallic'])
    g.l(g.op('ADD', g.rampe(t, .3, .7, .22, .40), g.op('MULTIPLY', vert, .35)), g.p.inputs['Roughness']); g.relief(g.op('SUBTRACT', 1., e), .9, .05); return g.m
LX = lambda x: x          # place finale d'un x de la gueule, quand elle est reduite et deplacee
def bouche_A(T_):
    '''Tete de vipere coulee en bronze, facon dragons de la fontaine Saint-Michel : l'arme crache par la gueule.'''
    br = mat_bronze_ecailles(); som = patine('bronze sombre', (.10,.055,.022), .5); acide = M['GOUTTE']; feu = mat_lueur('gorge verte', LX(6.0+DX[LIAISON]), LX(6.45+DX[LIAISON]), 1.5, .45); lampe(6.72, ZB-.02, 5); croc = patine('croc acier', (.55,.52,.44), .15, nu=(.8,.78,.7))
    canon(5.70, 6.02, .30, ZB, mat='ACIER', dedans=feu); tour([(5.80,.40),(5.82,.47),(5.90,.49),(5.98,.47),(6.0,.40)], M['LAITON'], (0,0,ZB), nom='bague'); tore(.475, .016, M['NOIR'], (5.80,0,ZB))
    corps([(5.96,0,ZB),(6.08,0,ZB),(6.20,0,ZB+.01),(6.34,0,ZB+.02)], lambda u, d: (.43-.05*u, .42-.13*u), lambda u, c: (0,0,1), br, 'cou bronze', n=48)
    e = 1.28; o = Vector((6.18,0,ZB+.03)); tete(o, (1,0,0), (0,0,1), e, br, .92, oeil=T_, metal=(som, acide, feu, croc)); a, b = -.92*.45, .92*.75
    R = lambda x, y, z, q: o+Vector((x*math.cos(q)+z*math.sin(q), y, -x*math.sin(q)+z*math.cos(q)))*e
    for q in (-1,1):
        for x, w, L in ((.62,.20,.075),(.52,.235,.065),(.42,.265,.060),(.32,.285,.055),(.90,.10,.055)): cable([R(x,q*w,-.03,a),R(x+.01,q*w,-.05-L,a)], .017*e, croc, [1,.12], 'dent')
        for x, w, L in ((.86,.085,.10),(.72,.150,.085),(.60,.185,.075),(.48,.215,.070),(.36,.24,.060)): cable([R(x,q*w,-.07,b),R(x-.01,q*w,-.05+L,b)], .017*e, croc, [1,.12], 'dent')
        for k, (h, L) in enumerate(((.17,.26),(.02,.33),(-.13,.25))): cable([R(.10,q*.30,h,0),R(-.08,q*.42,h*1.25,0),R(-.08-L*.6,q*(.47+.02*k),h*1.7,0)], .040*e, M['BRONZE'], [1.3,.85,.10], 'collerette')
    for k in range(6): x = .50-k*.14; h = .10+.030*k; cable([R(x,0,.19,a),R(x-.06,0,.20+h*.7,a),R(x-.17,0,.20+h,a)], .034*e, M['BRONZE'], [1.3,.8,.08], 'crete')
    for x, w, h in ((.93,.0,.34),(.80,.12,.16),(.62,-.18,.24)): v = R(x,w,-.13,b); goutte(v.x, v.y, v.z, h)
    for q, h in ((-1,.10),(1,.05)): v = R(.80,q*.11,-.30,a); goutte(v.x, v.y, v.z, h, .55)
def bouche_B(T_):
    '''Gros pavillon de bronze que l'acide a mange de l'interieur, facon Acidgat.'''
    from mathutils import noise
    canon(4.6, 6.02, .38, ZB, mat='ACIER', dedans=mat_lueur('fond de bouche', 5.5, 6.1, 1.3, .6)); lampe(6.75, ZB, 4); tour([(5.80,.40),(5.82,.50),(5.95,.52),(6.02,.50),(6.04,.40)], M['NOIR'], (0,0,ZB), nom='bride'); [boulon_x(5.80, .455, 2*pi*k/8+.2) for k in range(8)]
    pr = courbe([(6.0,.47),(6.15,.47),(6.25,.43),(6.50,.42),(6.75,.47),(6.98,.57),(7.10,.655)], 10); X0, X1 = 6.0, 7.10
    def ray(x):
        for (x0,r0),(x1,r1) in zip(pr, pr[1:]):
            if x0 <= x <= x1 and x1 > x0: return r0+(r1-r0)*(x-x0)/(x1-x0)
        return pr[-1][1]
    nx, na = 190, 380; bm = bmesh.new(); lay = bm.verts.layers.float.new('ronge'); V_ = []; F = []
    for i in range(nx+1):
        x = X0+(X1-X0)*i/nx; u = i/nx
        for k in range(na):
            a = 2*pi*k/na; n_ = Vector((x*1.0, math.cos(a)*.5, math.sin(a)*.5)); f = noise.noise(n_*4.2)+.45*noise.noise(n_*9.5)+.18*noise.noise(n_*21); f -= 1.05-1.12*max(0,(u-.16)/.84)**.75
            R_ = ray(x)+.010*noise.noise(n_*14)-.03*max(0,min(1,1+f/.18)); v = bm.verts.new((x, R_*math.cos(a), ZB+R_*math.sin(a))); v[lay] = max(0,min(1,1+f/.30)); V_.append(v); F.append(f)
    for i in range(nx):
        for k in range(na):
            q = (i*na+k, i*na+(k+1)%na, (i+1)*na+(k+1)%na, (i+1)*na+k)
            if sum(F[j] for j in q) < 0: bm.faces.new([V_[j] for j in q])
    bmesh.ops.delete(bm, geom=[v for v in bm.verts if not v.link_faces], context='VERTS')
    iles, vus = [], set()          # on ne garde que le morceau attache au canon
    for v in list(bm.verts):
        if v in vus: continue
        pile, ile = [v], []; vus.add(v)
        while pile:
            w = pile.pop(); ile.append(w)
            for e in w.link_edges:
                z = e.other_vert(w)
                if z not in vus: vus.add(z); pile.append(z)
        iles.append(ile)
    iles.sort(key=len); bmesh.ops.delete(bm, geom=[v for i in iles[:-1] for v in i], context='VERTS'); bord = [v for v in bm.verts if v.is_boundary and v.co.x > 6.3]
    for _ in range(5): bmesh.ops.smooth_vert(bm, verts=bord, factor=.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
    bas = sorted((tuple(v.co) for v in bord if v.co.z < ZB-.25), key=lambda c: c[2])
    g = reprendre(patine('bronze ronge', (.30,.165,.055), .8, 7, nu=(.80,.55,.25))); at = g.n('ShaderNodeAttribute'); at.attribute_name = 'ronge'; f = at.outputs['Fac']; c = g.p.inputs['Base Color'].links[0].from_socket
    g.l(g.mel(g.rampe(f, .25, .75), c, (.018,.028,.012)), g.p.inputs['Base Color']); g.p.inputs['Emission Color'].default_value = (*VERT,1); g.l(g.op('MULTIPLY', g.rampe(f, .72, 1.0, 0, 1.5), g.rampe(g.bruit(7,6,.65), .47, .60)), g.p.inputs['Emission Strength'])
    o = depuis_bm(bm, 'pavillon ronge', g.m); so = o.modifiers.new('e', 'SOLIDIFY'); so.thickness = .026; so.offset = -1 if False else 0
    tour([(5.95,.335),(6.62,.335),(6.62,.29),(5.95,.29)], mat_lueur('chemise verte', 6.0, 6.62, 1.2, .10), (0,0,ZB), ferme=True, nom='chemise')
    pris = []
    for c in bas:
        if all(abs(c[0]-q[0])+abs(c[1]-q[1]) > .13 for q in pris):
            pris.append(c); h = random.uniform(.08,.30)
            cable([(c[0],c[1],c[2]+.03),(c[0],c[1],c[2]-h*.35),(c[0]+.01,c[1],c[2]-h*.8)], .030, g.m, [1.2,.7,.25], 'bronze fondu')
            if len(pris) % 2: goutte(c[0]+.01, c[1], c[2]-h*.6, h*.5, .6)
        if len(pris) > 9: break
def boulon_x(x, r_, t, e=.034):
    tour([(-.05,e),(-.012,e),(0,e*1.5),(.02,e*1.5)], M['VIF'], (x,r_*math.cos(t),ZB+r_*math.sin(t)), n=6, nom='boulon')
def bouche_C(T_):
    '''Lance de pulverisateur de vigne : un collecteur de cuivre et cinq jets de laiton, croutes de bouillie bordelaise.'''
    bleu = patine('cuivre sulfate', (.46,.16,.07), 1.0, 0, (.07,.36,.48), nu=(.92,.48,.28)); jet = lum('jet', VERT, 2.2)
    canon(4.6, 6.02, .38, ZB, mat='ACIER', dedans=jet); tour([(5.86,.40),(5.88,.47),(5.98,.47),(6.0,.44)], M['NOIR'], (0,0,ZB), nom='bride'); [boulon_x(5.86, .435, 2*pi*k/8+.2, .026) for k in range(8)]
    tour(courbe([(5.98,.44),(6.06,.445),(6.18,.40),(6.30,.27),(6.38,.20),(6.44,.19)], 8), bleu, (0,0,ZB), n=72, nom='cone'); tour([(6.40,.20),(6.42,.245),(6.50,.245),(6.52,.20)], M['LAITON'], (0,0,ZB), n=8, nom='ecrou')
    tour(courbe([(6.50,.15),(6.56,.24),(6.66,.275),(6.76,.24),(6.82,.15)], 8), M['LAITON'], (0,0,ZB), n=64, nom='collecteur')
    def buse(pos, d, e):
        M_ = Matrix.Translation(Vector(pos)) @ Vector(d).normalized().to_track_quat('X','Z').to_matrix().to_4x4()
        for prof, mat, n in (([(-.06,.085),(.05,.085),(.07,.07)],M['VIF'],6), ([(.05,.062),(.16,.062),(.18,.10),(.26,.10),(.28,.085)],M['LAITON'],40), ([(.27,.090),(.33,.105),(.40,.105),(.47,.060),(.50,.042)],bleu,40), ([(.44,.026),(.503,.026)],jet,20)):
            o = tour([(x*e, y*e) for x, y in prof], mat, n=n, nom='buse'); o.data.transform(M_)
        for k in range(10): t = 2*pi*k/10; o = boite(((.365)*e, .106*e*math.cos(t), .106*e*math.sin(t)), (.055*e,.018*e,.018*e), M['VIDE'], 0, (t,0,0), 'molette'); o.matrix_world = M_ @ o.matrix_basis
        return M_ @ Vector((.50*e,0,0))
    bouts = [buse((6.82,0,ZB), (1,0,0), 1.35)]
    for k in range(4):
        t = pi/4+k*pi/2; c, s_ = math.cos(t), math.sin(t); P_ = lambda x, q: (x, q*c, ZB+q*s_)
        tuyau([P_(6.66,.24),P_(6.68,.36),P_(6.78,.45),P_(6.92,.47)], .052, 'CUIVRE'); bouts.append(buse(P_(6.94,.475), (1,.13*c,.13*s_), 1.05))
        o = tour([(-.05,.055),(.05,.055)], M['LAITON'], P_(6.68,.37), n=20, nom='robinet'); boite(P_(6.63,.50), (.045,.07,.07), M['LAITON'], .015, (t,0,0), 'cle'); cable([P_(6.66,.40),P_(6.63,.50)], .016, M['VIF'])
    tore(.44, .022, M['NOIR'], (6.86,0,ZB)); [cable([(6.86,.44*math.cos(t),ZB+.44*math.sin(t)),(6.40,.24*math.cos(t),ZB+.24*math.sin(t))], .018, M['NOIR'], nom='hauban') for t in (0,pi/2,pi,3*pi/2)]
    for v, h in zip(bouts, (.30,.0,.0,.20,.14)):
        if h: goutte(v.x-.02, v.y, v.z-.02, h, .7)
def bouche_D(T_):
    '''Bouteille cassee en guise de bouche : l'acide ne mange pas le verre.'''
    feu = mat_lueur('fond de bouche', 6.0, 6.3, 1.4, 1.1); lampe(6.50, ZB+.08, 7); canon(4.6, 6.02, .38, ZB, mat='ACIER', dedans=feu)
    tour([(5.84,.40),(5.86,.48),(6.0,.49),(6.10,.45),(6.12,.36)], M['NOIR'], (0,0,ZB), nom='mandrin'); [boulon_x(5.84, .445, 2*pi*k/8+.2, .028) for k in range(8)]
    pr = courbe([(6.02,.29),(6.22,.29),(6.34,.33),(6.50,.445),(6.68,.50),(7.0,.51),(7.7,.51)], 10)
    def ray(x):
        for (x0,r0),(x1,r1) in zip(pr, pr[1:]):
            if x0 <= x <= x1 and x1 > x0: return r0+(r1-r0)*(x-x0)/(x1-x0)
        return pr[-1][1]
    N = 15; ct = []
    for k in range(N): ct.append(((k+random.uniform(-.28,.28))/N, random.uniform(6.98,7.34) if k % 2 else random.uniform(6.62,6.80)))
    ct = [(ct[-1][0]-1, ct[-1][1])]+ct+[(ct[0][0]+1, ct[0][1])]
    def fin(u):
        u %= 1
        for (a0,x0),(a1,x1) in zip(ct, ct[1:]):
            if a0 <= u <= a1: k = (u-a0)/(a1-a0); return x0+(x1-x0)*(k**1.25 if x1 > x0 else 1-(1-k)**1.25)
        return 6.7
    na, nl = 360, 46; bm = bmesh.new(); ext, inte = [], []
    for j in range(nl+1):
        A, B_ = [], []
        for k in range(na):
            u = k/na; a = 2*pi*u; xf = fin(u); x = 6.02+(xf-6.02)*j/nl; q = ray(x); ep = .046*(1-.55*(j/nl)**4); A.append(bm.verts.new((x+.012*(j == nl), q*math.cos(a), ZB+q*math.sin(a)))); B_.append(bm.verts.new((x-.02*(j == nl), (q-ep)*math.cos(a), ZB+(q-ep)*math.sin(a))))
        ext.append(A); inte.append(B_)
    for S in (ext, inte):
        for A, B_ in zip(S, S[1:]):
            for k in range(na): bm.faces.new((A[k], A[(k+1)%na], B_[(k+1)%na], B_[k]))
    for A, B_ in ((ext[0],inte[0]),(ext[-1],inte[-1])):
        for k in range(na): bm.faces.new((A[k], A[(k+1)%na], B_[(k+1)%na], B_[k]))
    g = G('verre bouteille'); q = g.p.inputs; q['Base Color'].default_value = (.42,.80,.38,1); q['Transmission Weight'].default_value = 1; q['IOR'].default_value = 1.42; q['Roughness'].default_value = .02; g.relief(g.bruit(3.2,3,.5), .10, .05); depuis_bm(bm, 'tesson', g.m)
    tour([(6.10,.30),(6.12,.355),(6.20,.365),(6.26,.33)], M['CIRE'], (0,0,ZB), nom='cire'); tour([(6.58,.485),(6.59,.525),(6.65,.530),(6.66,.505)], M['NOIR'], (0,0,ZB), n=96, ferme=True, nom='cercle')
    for k in range(5): t = 2*pi*k/5+.35; cable([(x, (ray(x)+.022)*math.cos(t), ZB+(ray(x)+.022)*math.sin(t)) for x in (6.10,6.24,6.36,6.48,6.62)], .024, M['NOIR'], nom='griffe'); sphere(.034, (6.62,(ray(6.62)+.035)*math.cos(t),ZB+(ray(6.62)+.035)*math.sin(t)), M['VIF'], nom='rivet griffe')
    cable([(6.135+.012*k/6+.006*(k%2), .372*math.cos(2*pi*k/12), ZB+.372*math.sin(2*pi*k/12)) for k in range(61)], .0085, M['VIF'], nom='fil de fer', res=4)
    L_ = M['GOUTTE']
    sphere(.30, (6.52,0,ZB-.335), L_, (.95,.75,.22), nom='flaque'); tour([(6.18,.24),(6.20,.24)], feu, (0,0,ZB), nom='fond'); [sphere(random.uniform(.010,.028), (random.uniform(6.35,6.75), random.uniform(-.2,.2), ZB-.27+random.uniform(-.02,.02)), M['GOUTTE'], nom='bulle') for _ in range(16)]
    for u, h in ((.755,.34),(.70,.20),(.815,.14),(.63,.24)): x = fin(u)-.03; a = 2*pi*u; goutte(x, (ray(x)-.02)*math.cos(a), ZB+(ray(x)-.02)*math.sin(a), h, .8)

# ---- partie 4 : pas de lame, decision de l'utilisateur (la gueule suffit). Les 4 essais restent dans arme-v6-lames.py
# ---- partie 5 : le barillet. A poivriere, B bouteilles muselees, C tube unique, D ampoules
BARILLET = 'D'          # VALIDE : ampoules sanglees
ZF = -.08          # hauteur de l'axe du barillet
def au(x, r_, t): return (x, r_*math.cos(t), ZF+r_*math.sin(t))
def barillet_A():
    '''Bloc d'acier cannele, facon poivriere : l'acide ne se voit que par six fentes.'''
    n = 180; bm = bmesh.new(); an = []
    def ray(t): u = abs(((t/(2*pi)*6) % 1)-.5)*2; return .485-.085*max(0,min(1,(u-.52)/.48))**1.0
    for x, k in ((3.95,.93),(3.985,1),(4.665,1),(4.70,.93)): an.append([bm.verts.new(au(x, ray(2*pi*i/n)*k, 2*pi*i/n)) for i in range(n)])
    for A, B_ in zip(an, an[1:]):
        for i in range(n): bm.faces.new((A[i], A[(i+1)%n], B_[(i+1)%n], B_[i]))
    bm.faces.new(an[0]); bm.faces.new(an[-1]); depuis_bm(bm, 'barillet plein', brosse('acier barillet', (.060,.064,.070), .30, rouille=.25), .008)
    ac = mat_acide('acide fente', .85)
    for k in range(6):
        t = 2*pi*(k+.5)/6
        for r_, L_, e, m in ((.480,.215,.040,M['LAITON']),(.503,.200,.027,ac)): cable([au(4.32-L_,r_,t), au(4.32,r_,t), au(4.32+L_,r_,t)], e, m, nom='fente'); [sphere(e, au(4.32+q*L_,r_,t), m, nom='fente') for q in (-1,1)]
        boite(au(4.02,.455,t), (.05,.05,.030), M['VIDE'], .006, (t,0,0), 'cran')
def barillet_B():
    '''Six petites bouteilles de champagne, bouchon et muselet de fil de fer, tenues par deux flasques.'''
    g = G('verre champagne'); q = g.p.inputs; q['Base Color'].default_value = (.40,.68,.34,1); q['Transmission Weight'].default_value = 1; q['IOR'].default_value = 1.25; q['Roughness'].default_value = .03; ac = mat_acide('acide bouteille', .10, .42); lg = simple('liege', (.36,.20,.09), .8)
    pr = courbe([(3.99,.075),(4.0,.112),(4.03,.120),(4.28,.120),(4.36,.108),(4.44,.062),(4.52,.045),(4.58,.044)], 6)
    for k in range(6):
        t = 2*pi*k/6+pi/6; pos = (0, .355*math.cos(t), ZF+.355*math.sin(t)); tour(pr, g.m, pos, n=40, nom='bouteille'); tour([(a, max(.01,b-.022)) for a, b in pr if a < 4.42], ac, pos, n=32, nom='acide bouteille'); tour([(4.555,.044),(4.56,.056),(4.585,.056),(4.59,.044)], g.m, pos, n=32, nom='bague')
        tour(courbe([(4.58,.036),(4.62,.038),(4.65,.056),(4.69,.056),(4.71,.030)],5), lg, pos, n=28, nom='bouchon'); tore(.052, .0055, M['VIF'], (4.55,pos[1],pos[2]))
        for a in range(4): b = pi*a/2+.4; c, d = math.cos(b), math.sin(b); cable([(4.55,pos[1]+.054*c,pos[2]+.054*d),(4.63,pos[1]+.062*c,pos[2]+.062*d),(4.69,pos[1]+.052*c,pos[2]+.052*d),(4.715,pos[1]+.018*c,pos[2]+.018*d)], .0055, M['VIF'], nom='muselet', res=6)
    for x, r_, e in ((4.02,.42,.035),(4.33,.40,.03)): tour([(x,r_-.02),(x+.006,r_),(x+e-.006,r_),(x+e,r_-.02)], M['NOIR'], (0,0,ZF), n=72, nom='flasque')
    tour([(3.93,.16),(4.73,.16)], M['NOIR'], (0,0,ZF), nom='moyeu')
def barillet_C(L):
    '''Un seul gros tube de verre gradue entre deux flasques : on lit ce qu'il reste d'acide.'''
    niv = ZF+.13; o = tour([(4.03,.375),(4.63,.375)], mat_liquide('acide tube', (.55,.92,.25), 1.3, (.24,.66,.03), .34), (0,0,ZF), n=80, nom='acide tube'); me = o.data; me.transform(Matrix.Translation(o.location)); o.location = (0,0,0); bm = bmesh.new(); bm.from_mesh(me)
    q = bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=(0,0,niv), plane_no=(0,0,1), clear_outer=True); bmesh.ops.holes_fill(bm, edges=[e for e in q['geom_cut'] if isinstance(e, bmesh.types.BMEdge)], sides=0); bm.to_mesh(me); bm.free()
    tour([(4.02,.415),(4.64,.415),(4.64,.385),(4.02,.385)], verre_teinte('verre tube', (.86,.94,.86)), (0,0,ZF), n=96, ferme=True, nom='tube verre'); tour([(4.0,.085),(4.66,.085)], M['LAITON'], (0,0,ZF), nom='axe')
    for x0, x1 in ((3.93,4.03),(4.63,4.73)): tour([(x0,.44),(x0+.015,.475),(x1-.015,.475),(x1,.44)], M['NOIR'], (0,0,ZF), n=80, nom='flasque'); tour([(x0+.032,.482),(x1-.032,.482)], M['LAITON'], (0,0,ZF), n=80, nom='cercle laiton')
    for k in range(4): t = pi/4+k*pi/2; cable([au(4.02,.445,t), au(4.33,.445,t), au(4.64,.445,t)], .016, M['VIF'], nom='tirant')
    bu = mat_bulle(); billes([(Vector(au(random.uniform(4.06,4.60), .36, random.uniform(pi*.95,pi*1.45))), random.choice((.006,.009,.013))) for _ in range(46)], bu, 'bulles tube')
    for k in range(6): t = pi+.30-.17*k; boite(au(4.11,.418,t), (.10 if k % 2 == 0 else .06,.004,.010), M['CREME'], 0, (t+pi/2,0,0), 'graduation')
def barillet_D():
    '''Ampoules de verre serrees par deux sangles de cuir, comme une cartouchiere.'''
    tour([(3.94,.33),(3.96,.375),(4.69,.375),(4.71,.33)], M['NOIR'], (0,0,ZF), n=72, nom='tambour'); g = G('verre ampoule'); q = g.p.inputs; q['Base Color'].default_value = (.93,.98,.90,1); q['Transmission Weight'].default_value = 1; q['IOR'].default_value = 1.15; q['Roughness'].default_value = .02; ac = mat_acide('acide ampoule', .16, .50)
    pr = courbe([(3.99,.020),(4.005,.044),(4.03,.050),(4.42,.050),(4.47,.036),(4.51,.017),(4.56,.020),(4.63,.013),(4.67,.004)], 5); N = 20
    for k in range(N):
        t = 2*pi*k/N+.08; pos = (0,.425*math.cos(t),ZF+.425*math.sin(t)); tour(pr, g.m, pos, n=24, nom='ampoule'); tour([(a,max(.003,b-.011)) for a, b in pr if a < 4.44], ac, pos, n=20, nom='acide ampoule'); tour([(4.455,.043),(4.47,.050),(4.50,.044),(4.56,.022),(4.64,.012),(4.655,.003)], M['LAITON'], pos, n=20, nom='coiffe')
    for x in (4.09, 4.33):
        tour([(x,.474),(x+.004,.488),(x+.066,.488),(x+.07,.474)], M['CUIR'], (0,0,ZF), n=96, ferme=True, nom='sangle'); [sphere(.009, au(x+.035,.489,2*pi*k/N+.08+pi/N), M['LAITON'], nom='rivet sangle') for k in range(N)]
    for x in (4.125, 4.365): t = pi+.32; boite(au(x,.492,t), (.108,.016,.108), M['LAITON'], .006, (t,0,0), 'boucle'); boite(au(x,.496,t), (.074,.016,.074), M['CUIR'], .004, (t,0,0), 'cuir boucle')

# ---- partie 6 : la liaison entre les ampoules et la gueule. A cou de vipere, B conduits a venin, C cone court, D cou de cuir lace
LIAISON = 'C'          # VALIDE : cone court
DX = dict(A=-.85, B=-.80, C=-.92, D=-.80)          # recul de la gueule : le cou est plus court qu'avec le manchon
X0L = 4.70          # sortie de la couronne d'ampoules
def liaison():
    '''Couronne ou s'emboitent les ampoules, puis le cou choisi, puis la gueule reculee.'''
    avant = set(bpy.context.scene.objects); globals()['bouche_'+BOUCHE](TEINTE[ACIDE]); dx = DX[LIAISON]; ZH = ZF if LIAISON in 'BC' else ZB          # B et C : gueule dans l'axe du barillet
    for o in [o for o in bpy.context.scene.objects if o not in avant]:
        if LIAISON in 'AD' and o.name.split('.')[0] in ('bague','anneau'): bpy.data.objects.remove(o); continue
        if LIAISON == 'A' and o.name.startswith('cou bronze'): bpy.data.objects.remove(o); continue
        if LIAISON == 'B' and o.type == 'MESH':
            for i, m in enumerate(o.data.materials):
                if m == M['ACIER']: o.data.materials[i] = M['NOIR']
        o.location.x += dx; o.location.z += ZH-ZB
    tour([(4.625,.20),(4.63,.470),(4.642,.486),(4.715,.486),(4.73,.470),(4.735,.20)], M['LAITON'], (0,0,ZF), n=96, nom='couronne')
    for k in range(20): t = 2*pi*k/20+.08; tour([(4.578,.032),(4.584,.041),(4.64,.041)], M['LAITON'], (0,.425*math.cos(t),ZF+.425*math.sin(t)), n=20, nom='douille')
    X1 = 5.98+dx; sm = lambda u: u*u*(3-2*u); zc = lambda x: ZF+(ZH-ZF)*sm(max(0,min(1,(x-X0L)/(X1-X0L)))); axe_ = [(X0L+(X1-X0L)*k/7, 0, zc(X0L+(X1-X0L)*k/7)) for k in range(8)]
    ray = lambda u, a=.47, b=.43, c=.055: a+(b-a)*u-c*math.sin(pi*u)
    if LIAISON == 'A':          # les ecailles de bronze continuent jusqu'aux ampoules
        XF = 6.34+dx; w_ = lambda x: max(0, (x-X1)/(XF-X1)); v_ = lambda x: min(1, (x-X0L)/(X1-X0L)); xu = lambda u: X0L+(XF-X0L)*u
        corps([(xu(k/11), 0, zc(xu(k/11))+.02*w_(xu(k/11))) for k in range(12)], lambda u, d: (ray(v_(xu(u)), .47, .43, .03)-.05*w_(xu(u)), ray(v_(xu(u)), .47, .42, .025)-.13*w_(xu(u))), lambda u, c: (0,0,1), mat_bronze_ecailles(), 'cou de vipere', n=64)
    if LIAISON == 'B':          # dix conduits de cuivre torsades autour d'un canon fin
        corps(axe_, lambda u, d: (.315,.315), lambda u, c: (0,0,1), brosse('acier canon fin', (.060,.064,.070), .30, rouille=.25), 'canon fin', n=48); X2 = 5.84+dx
        for k in range(10):
            t = 2*pi*(2*k+.5)/20+.08; q = []
            for i in range(7): u = i/6; x = X0L+(X2-X0L)*u; a = t+.30*sm(u); R_ = .425-.030*u-.035*math.sin(pi*u); q.append((x, R_*math.cos(a), zc(x)+R_*math.sin(a)))
            cable(q, .040, M['CUIVRE'], nom='conduit', res=10); tour([(X0L+.02,.050),(X0L+.05,.055),(X0L+.09,.055),(X0L+.10,.045)], M['LAITON'], (0,.425*math.cos(t),ZF+.425*math.sin(t)), n=6, nom='ecrou conduit')
    if LIAISON == 'C':          # simple cone d'acier sombre, l'arme la plus courte
        corps([(X0L+.20*k/7, 0, ZF) for k in range(8)], lambda u, d: (.465-.03*u,)*2, lambda u, c: (0,0,1), brosse('acier cone', (.060,.064,.070), .30, rouille=.25), 'cone', n=72)
        for k in range(12): t = 2*pi*k/12; sphere(.018, (X0L+.085, .455*math.cos(t), ZF+.455*math.sin(t)), M['LAITON'], (.6,1,1), nom='rivet cone')
    if LIAISON == 'D':          # meme cuir que les sangles, lace du cote visible
        g = G('cuir cou'); t_ = g.bruit(4,7,.65); c = g.mel(g.rampe(t_, .35, .65), (.030,.013,.007), (.105,.045,.020)); g.l(g.mel(g.op('MULTIPLY', g.rampe(g.aretes(.05), .01, .10), .7), c, (.26,.14,.07)), g.p.inputs['Base Color']); g.l(g.rampe(t_, .3, .7, .38, .62), g.p.inputs['Roughness']); g.relief(g.op('ADD', g.op('MULTIPLY', g.bruit(60,4,.6), .8), g.bruit(9,6,.7)), .8, .03)
        rr = lambda x, e=0: ray((x-X0L)/(X1-X0L), .47, .43, .035)+e; P_ = lambda x, t, e=0: (x, rr(x,e)*math.cos(t), zc(x)+rr(x,e)*math.sin(t))
        corps(axe_, lambda u, d: (ray(u, .47, .43, .035),)*2, lambda u, c: (0,0,1), g.m, 'cou de cuir', n=72); xs = [X0L+.09+k*(X1-X0L-.19)/3 for k in range(4)]; T = pi-.12
        cable([P_(X0L+.04+k*(X1-X0L-.08)/8, T, -.004) for k in range(9)], .012, M['VIDE'], nom='couture')
        for q in (-1,1):
            for x in xs: sphere(.021, P_(x, T+q*.17, .001), M['LAITON'], nom='oeillet')
            for i, (a, b) in enumerate(zip(xs, xs[1:])): u, v = (q, -q) if i % 2 else (-q, q); cable([P_(a, T+u*.17, .008), P_((a+b)/2, T, .020+.006*q), P_(b, T+v*.17, .008)], .0125, M['CUIR'], nom='lacet', res=8)
        for x in (X1-.01,): tour([(x-.03,rr(x)-.01),(x-.022,rr(x)+.014),(x+.022,rr(x)+.014),(x+.03,rr(x)-.01)], M['LAITON'], (0,0,zc(x)), n=80, nom='cercle cou')

# ---- partie 7 : le corps. A pompe en fonte, B reservoir de cuivre, C bascule de fusil a chiens, D fut de noyer
CORPS = 'B'          # VALIDE : reservoir de cuivre
def cote_joueur(f, xc=3.0):
    '''Construit f() cote visible, puis lui fait faire demi-tour : la bonbonne cache un cote, le joueur voit l'autre.'''
    avant = set(bpy.context.scene.objects); f(); bpy.context.view_layer.update(); R_ = Matrix.Translation((xc,0,0)) @ Matrix.Rotation(pi, 4, 'Z') @ Matrix.Translation((-xc,0,0))
    for o in [o for o in bpy.context.scene.objects if o not in avant]: o.matrix_world = R_ @ o.matrix_world
def corps_A():
    '''Pompe a main en fonte, facon Japy : un tambour plat, un couvercle boulonne, un levier.'''
    x, z, R = 2.98, -.08, .44; fo = fonte('fonte pompe'); tour([(-.29,.40),(-.27,R),(.27,R),(.29,.40)], fo, (x,0,z), 'Y', n=96, nom='tambour pompe')
    tour([(2.10,.23),(3.86,.23)], fo, (0,0,z), nom='tubulure')
    for a in (2.16,3.62): tour([(a,.24),(a+.01,.33),(a+.09,.33),(a+.10,.24)], fo, (0,0,z), n=72, nom='bride')
    def cote():
        x_c = 6-x; tour([(.27,.40),(.28,.465),(.325,.465),(.335,.45),(.335,.33),(.355,.31),(.365,.12)], fo, (x_c,0,z), 'Y', n=96, nom='couvercle'); tour([(.36,.115),(.40,.115),(.42,.095),(.46,.09),(.475,.06)], M['LAITON'], (x_c,0,z), 'Y', nom='moyeu')
        for k in range(8): t = 2*pi*k/8+pi/8; _face_(tour([(0,.034),(.028,.034),(.036,.027)], M['VIF'], (x_c+.395*math.cos(t),-.335,z+.395*math.sin(t)), n=6, nom='boulon pompe'))
        for s_, dz in (('PARIS',.205),('N° 3',-.205)): texte(s_, (x_c,-.366,z+dz), .125, M['LAITON'], .010)
        cable([(x_c,-.43,z),(x_c+.16,-.46,z+.18),(x_c+.34,-.50,z+.40)], .030, M['VIF'], [1.25,1,.9], 'levier pompe'); sphere(.068, (x_c+.37,-.505,z+.435), M['BOIS'], nom='pommeau')
    cote_joueur(cote)
def corps_B():
    '''Reservoir de sulfateuse : un simple cylindre de cuivre, deux cercles de laiton, un cadran.'''
    z = -.10; cu = patine('cuivre reservoir', (.50,.17,.075), .55, nu=(.92,.48,.28))
    tour(courbe([(2.12,.16),(2.20,.24),(2.32,.35),(2.48,.390),(2.8,.392),(3.2,.392),(3.46,.390),(3.62,.35),(3.74,.24),(3.86,.17)], 6), cu, (0,0,z), n=96, nom='reservoir')
    for x in (2.54,3.40): tour([(x-.045,.388),(x-.038,.408),(x+.038,.408),(x+.045,.388)], M['LAITON'], (0,0,z), n=96, nom='cercle reservoir')
    tour([(0,.13),(.05,.13),(.06,.10),(.10,.10),(.11,.125),(.17,.125),(.185,.10)], M['LAITON'], (2.97,0,z+.375), 'Z', n=10, nom='bouchon')
    cote_joueur(lambda: manometre(6-2.97, -.372, z+.02, .155))
def corps_C():
    '''Bascule de vieux fusil de chasse a deux chiens, clin d'oeil au Blundergat.'''
    ac = brosse('acier bascule', (.060,.064,.070), .30, rouille=.25); pr = lisse([(2.10,.17),(2.45,.20),(2.95,.27),(3.45,.33),(3.84,.33),(3.86,-.10),(3.84,-.48),(3.2,-.50),(2.6,-.50),(2.12,-.42)], 6)
    profil(pr, .58, ac, 'bascule', bev=.09, seg=5)
    ch = lisse([(-.06,-.06),(.07,-.06),(.075,.08),(.13,.17),(.115,.225),(.05,.215),(-.03,.175),(-.13,.215),(-.20,.265),(-.215,.235),(-.15,.13),(-.075,.06)], 5)
    for y in (-.15,.15): profil([(2.62+a, .22+b) for a, b in ch], .085, M['VIF'], 'chien', y=y, bev=.008)
    def cote():
        X = lambda x: 6-x; pl_ = lisse([(X(2.34),.02),(X(2.75),.09),(X(3.30),.14),(X(3.62),.06),(X(3.60),-.22),(X(3.10),-.35),(X(2.50),-.30),(X(2.26),-.14)], 6); profil(pl_, .03, M['LAITON'], 'platine', y=-.298, bev=.010)
        texte('CAVE 18', (X(2.98),-.314,-.115), .17, M['VIDE'], .002)
        for a, b in ((2.42,-.11),(3.50,-.04)): vis(X(a), -.312, b, M['VIF'], M['VIDE'], .030)
    cote_joueur(cote)
def corps_D():
    '''Le noyer de la crosse continue jusqu'au barillet : une seule piece de bois, une plaque.'''
    pr = lisse([(2.10,.17),(2.45,.21),(2.95,.27),(3.40,.31),(3.70,.31),(3.72,-.10),(3.70,-.47),(3.2,-.50),(2.6,-.50),(2.12,-.42)], 6)
    profil(pr, .60, M['BOIS'], 'fut noyer', bev=.16, seg=7); profil([(3.56,-.505),(3.56,.335),(3.84,.335),(3.84,-.505)], .64, M['NOIR'], 'virole', bev=.05)
    cote_joueur(lambda: plaque(6-2.92, -.10, .62, .27, -.302, ['ACIDE','NE PAS BOIRE'], t=.082))
def _face_(o): o.rotation_euler = (0,0,-pi/2); return o

# ---- partie 8 : crosse et poignee. A noyer et cuir, B tube d'acier, C vieux fusil, D manche de pelle
CROSSE = 'A'
def mat_noyer(nom, col=(.095,.036,.014), coat=.35):
    '''Noyer huile : fil long et fin, sans les grosses rayures de l'ancienne matiere.'''
    def b(g):
        v = g.bruit(2.2,6,.6,(.45,4,5)); f = g.bruit(10,5,.7,(.6,18,26)); c = g.mel(g.rampe(v,.30,.70), x_(col,.50), x_(col,1.45)); c = g.mel(g.op('MULTIPLY', g.rampe(f,.52,.70),.6), c, x_(col,.25))
        return c, g.rampe(f,.3,.7,.34,.56), cst(g,0), g.op('MULTIPLY', g.op('SUBTRACT', 1., g.rampe(f,.52,.7)), .5)
    return usee(nom, b, nu=(.24,.13,.065), rouille=0, coul=.35, coat=coat, force=.35, dist=.014)
def mat_cuir(nom, a=(.030,.013,.007), b=(.105,.045,.020)):
    g = G(nom); t = g.bruit(4,7,.65); c = g.mel(g.rampe(t, .35, .65), a, b); g.l(g.mel(g.op('MULTIPLY', g.rampe(g.aretes(.05), .01, .10), .7), c, (.26,.14,.07)), g.p.inputs['Base Color']); g.l(g.rampe(t, .3, .7, .38, .62), g.p.inputs['Roughness']); g.relief(g.op('ADD', g.op('MULTIPLY', g.bruit(60,4,.6), .8), g.bruit(9,6,.7)), .8, .03); return g.m
AXE_P = [(2.86,0,-.56),(2.82,0,-.84),(2.73,0,-1.12),(2.65,0,-1.40),(2.62,0,-1.56)]          # axe de la poignee
ROUGE_AK = (.150,.040,.013)          # noyer rougeatre des AK
AK_CROSSE = [(2.12,.07),(1.80,.035),(1.40,-.03),(1.00,-.10),(.66,-.155),(.60,-.20),(.565,-.55),(.60,-.90),(.66,-.925),(1.00,-.76),(1.35,-.57),(1.65,-.40),(1.85,-.32),(2.12,-.30)]
AK_POIGNEE = [(2.67,-.56),(3.01,-.56),(3.005,-.72),(2.95,-.92),(2.875,-1.14),(2.82,-1.36),(2.80,-1.47),(2.70,-1.53),(2.50,-1.48),(2.45,-1.40),(2.485,-1.24),(2.57,-1.02),(2.635,-.82)]
def bois_ak(nom='noyer rouge'): return mat_noyer(nom, ROUGE_AK, .55)
def collier_ak(court=False):
    '''Queue de carcasse en acier, rivetee, avec l'anneau de sangle du cote joueur.'''
    ac = brosse('acier carcasse', (.060,.064,.070), .30, rouille=.35); profil([(2.28,.13),(2.02,.12),(1.98,.08),(1.98,-.31),(2.03,-.36),(2.28,-.36)], .44, ac, 'queue de carcasse', bev=.045, seg=4); tour([(2.15,.20),(2.155,.325),(2.18,.345),(2.27,.375),(2.36,.398),(2.44,.408),(2.45,.402),(2.45,.38)], ac, (0,0,-.10), n=96, nom='coupelle')
    def cote():
        if not court: profil([(6-1.70,.045),(6-1.72,-.355),(6-2.00,-.31),(6-2.00,.075)], .012, ac, 'patte', y=-.178, bev=.004); [_face_(tour([(-.01,.030),(.010,.028),(.022,.016),(.026,.002)], M['VIF'], (6-1.80,-.184,z), n=16, nom='rivet')) for z in (-.05,-.26)]
        for z in (() if court else (-.02,-.26)): _face_(tour([(-.01,.036),(.010,.034),(.026,.020),(.030,.002)], M['VIF'], (6-2.07,-.220,z), n=16, nom='rivet'))
    cote_joueur(cote)
    if not court: boite((1.86,.195,-.155), (.13,.03,.05), M['VIF'], .008, nom='pontet sangle'); tore(.075, .013, M['VIF'], (1.86,.225,-.235), (0,0,pi/2+.35), 'anneau sangle')
def poignee_ak(mat, y=.29):
    profil(lisse(AK_POIGNEE, 6), y, mat, 'poignee', bev=.11, seg=7); boite((2.645,0,-1.515), (.10,.10,.03), M['VIF'], .01, (0,.18,0), 'vis poignee')
def plaque_ak():
    profil(lisse([(.625,-.165),(.575,-.165),(.545,-.22),(.515,-.55),(.545,-.89),(.585,-.955),(.64,-.945),(.60,-.88),(.565,-.55),(.60,-.22)], 5), .30, M['NOIR'], 'plaque de couche', bev=.018, seg=3)
def crosse_A():
    '''L'AK classique : crosse et poignee en noyer rouge, plaque de couche en acier.'''
    n = bois_ak(); collier_ak(); profil(lisse(AK_CROSSE, 6), .33, n, 'crosse', bev=.12, seg=7); plaque_ak(); poignee_ak(n)
def crosse_B():
    '''La crosse repliable en acier de l'AKS, poignee en bois.'''
    collier_ak(True); ac = brosse('acier crosse pliante', (.060,.064,.070), .30, rouille=.35)
    for q in (-1,1):
        profil([(2.10,-.07),(2.10,-.20),(2.02,-.215),(.68,-.40),(.62,-.40),(.62,-.31),(.70,-.29),(2.02,-.055)], .045, ac, 'bras', y=q*.205, bev=.012); o = tour([(0,.092),(.03,.092),(.042,.078),(.046,.03)], M['VIF'], (2.05,q*.225,-.135), n=40, nom='pivot'); o.rotation_euler = (0,0,q*pi/2)
    profil(lisse([(.70,-.06),(.63,-.05),(.575,-.12),(.55,-.45),(.585,-.80),(.65,-.87),(.71,-.85),(.655,-.78),(.62,-.45),(.645,-.14)], 5), .50, ac, 'talon plie', bev=.022, seg=3); poignee_ak(bois_ak())
def crosse_C():
    '''L'AK habillee de cuir, comme les sangles des ampoules.'''
    n = bois_ak(); cu = mat_cuir('cuir crosse'); collier_ak(); profil(lisse(AK_CROSSE, 6), .33, n, 'crosse', bev=.12, seg=7); plaque_ak()
    e = [(1.36,.005),(1.20,-.035),(1.00,-.075),(.78,-.115),(.74,-.30),(.735,-.55),(.75,-.90),(.80,-.895),(1.00,-.79),(1.20,-.685),(1.36,-.60),(1.385,-.30)]; profil(lisse(e, 6), .365, cu, 'etui', bev=.125, seg=7)
    def cote():
        for k in range(5):
            z = -.17-k*.135; X = 6-1.06
            for q in (-1,1): _face_(tour([(-.005,.024),(.008,.024),(.010,.012)], M['LAITON'], (X+q*.085,-.183,z), n=20, nom='oeillet'))
            if k < 4: [cable([(X-q*.085,-.188,z),(X,-.200-.006*q,z-.0675),(X+q*.085,-.188,z-.135)], .012, M['CUIR'], nom='lacet', res=8) for q in (-1,1)]
    cote_joueur(cote)
    ax = [(2.84,0,-.56),(2.80,0,-.80),(2.72,0,-1.06),(2.645,0,-1.30),(2.62,0,-1.46)]
    corps(ax, lambda u, d: (.128+.010*abs(math.sin(u*pi*13)), .175-.010*math.sin(pi*u)+.010*abs(math.sin(u*pi*13))), lambda u, c: (-1,0,0), cu, 'poignee cuir', n=48, pas=.006); boite((2.61,0,-1.475), (.36,.27,.04), M['NOIR'], .015, (0,.18,0), 'talon poignee')
def crosse_D():
    '''Une crosse d'AK ajouree au centre, plus legere, facon fusil de tireur.'''
    n = bois_ak(); collier_ak(); o = profil(lisse(AK_CROSSE, 6), .33, n, 'crosse', bev=.10, seg=6)
    k = profil(lisse([(1.52,-.13),(1.20,-.185),(.90,-.24),(.80,-.29),(.775,-.52),(.80,-.70),(.88,-.72),(1.15,-.585),(1.42,-.42),(1.58,-.27)], 6), 1., n, 'coupe', bev=0); k.hide_render = True; k.display_type = 'WIRE'
    m = o.modifiers.new('ajour', 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.object = k; m.solver = 'EXACT'; o.modifiers.move(len(o.modifiers)-1, 0); plaque_ak(); poignee_ak(n)

# ---- volumes de base
def a55C():
    T_ = TEINTE[ACIDE]; M['GOUTTE'] = lum('goutte', T_, 1.1)
    L = mat_liquide('acide', *dict(A=((.30,.74,.06),3.2,(.14,.62,.03),.09), B=((.62,.80,.08),3.0,(.50,.70,.02),.20), C=dict(A=((.80,.92,.35),.9,(.42,.62,.05),.10), B=((.42,.55,.06),3.4,(.30,.50,.03),.05), C=((.72,.82,.25),1.2,(.40,.52,.05),.08), D=((.70,.92,.30),1.0,(.28,.66,.05),.11))[SERPENT], D=((.20,.85,.10),3.0,T_,.30))[ACIDE]); bonbonne(L); globals()['crosse_'+CROSSE]()
    globals()['corps_'+CORPS](); profil([(2.2,-.46),(3.96,-.46),(3.88,-.62),(2.28,-.62)], .38, M['NOIR'], 'dessous', bev=.025); pontet(3.08,-.60); tour([(3.84,.34),(3.86,.42),(3.90,.42),(3.92,.34)],V('NOIR'),(0,0,ZF)); tour([(3.90,.10),(4.80,.10)],V('NOIR'),(0,0,ZF)); globals()['barillet_'+BARILLET](*((L,) if BARILLET == 'C' else ()))

# ---- matieres et details
def p55C():
    matieres_pro(BRIN=bois('brin osier',(.21,.115,.042)), OLIVE=peinture('olive militaire', (.10,.115,.042), (.26,.08,.035), rouille=1.), GRIP=cuir_grain('poignee cuir', (.11,.05,.022)), ACIER=patine('acier ronge acide', (.13,.14,.13), .85, 0, (.16,.42,.10), nu=(.55,.55,.5)), LAITON=patine('laiton verdi', (.46,.27,.08), .8, nu=(.88,.66,.32)))
    a55C(); attache(2.3,-.56); M['GOUTTE'] = mat_acide(); liaison()

# ---- refonte : l'arme entiere en sarbacane. A cuivre et cuir, B bambou, C canne de souffleur de verre, D vipere enroulee
SARBA = 'D'; ECH = .60; XG = 4.90          # taille de la gueule et des ampoules, x ou elles commencent
POSES['PEND'] = ((0,0,0),(-.28,0,-.96)); POSES['HAUT'] = ((0,0,0),(.10,0,.995)); POSES['BAS'] = ((0,0,0),(-.06,0,-.998))
def groupe(f, e, de, vers, rz=0):
    '''Construit f(), puis reduit l'ensemble de e autour du point de et le pose en vers.'''
    avant = set(bpy.context.scene.objects); f(); bpy.context.view_layer.update(); m = Matrix.Translation(Vector(vers)) @ Matrix.Rotation(math.radians(rz), 4, 'Z') @ Matrix.Scale(e, 4) @ Matrix.Translation(-Vector(de))
    for o in [o for o in bpy.context.scene.objects if o not in avant]:
        o.matrix_world = m @ o.matrix_world
        if o.type == 'LIGHT': o.data.energy *= e*e
# ---- les tubes verts sont des flechettes entieres : queue, reservoir de venin, pointe. A pompon, B curare, C bistrot, D crochet
FLECHE = 'A'          # VALIDE : pompon rouge ; c'est le chargeur, 16 flechettes autour du canon. Les 4 versions precedentes (pointes plus grandes) sont dans arme-v15-flechettes.py
PF = .108; NF = 16; RV = .055          # ouverture vers l'avant, nombre de flechettes, rayon du reservoir
def rf(x): return .436+PF*(x-3.96)
def pose(o, p, t, pente, a=0):
    '''Place un objet construit le long de X : pied p, ecarte de l'axe de pente ; son -Y regarde dehors.'''
    d = Vector((1, pente*math.cos(t), pente*math.sin(t))).normalized(); dehors = Vector((0,math.cos(t),math.sin(t))); y = -(dehors-d*dehors.dot(d)).normalized(); z = d.cross(y)
    o.matrix_world = Matrix.Translation(Vector(p)) @ Matrix((d,y,z)).transposed().to_4x4() @ Matrix.Rotation(a, 4, 'X'); return o
def touffe(mat, x0, L, R):
    '''Coeur irregulier et fibres folles, de x0 a x0+L.'''
    o = tour(courbe([(0,.30*R),(.12,.82*R),(.40,R),(.72,.78*R),(1,.32*R)],6), mat, n=28, nom='touffe'); vs, es = [], []
    for v in o.data.vertices: k = random.uniform(.88,1.10); v.co = (x0+v.co.x*L, v.co.y*k, v.co.z*k)
    for i in range(170):
        x = random.uniform(.03,.92); a = random.uniform(0,2*pi); Q = R*math.sin(pi*min(1,x*.86+.08))**.6; e = random.uniform(.004,.013); w = .0011; u = random.uniform(-.035,.015)
        A = Vector((x0+x*L,Q*.9*math.cos(a),Q*.9*math.sin(a))); B_ = Vector((A.x+u,(Q+e)*math.cos(a+u*4),(Q+e)*math.sin(a+u*4))); C_ = Vector((A.x+u*2.1,(Q+e*.8)*math.cos(a+u*9),(Q+e*.8)*math.sin(a+u*9))); q = Vector((0,-math.sin(a),math.cos(a)))*w; j = len(vs)
        vs += [A-q,A+q,B_-q,B_+q,C_]; es += [(j,j+1,j+3,j+2),(j+2,j+3,j+4)]
    me = bpy.data.meshes.new('fibres'); me.from_pydata([tuple(v) for v in vs], [], es); bm = bmesh.new(); bm.from_mesh(o.data); bm.from_mesh(me); bm.to_mesh(o.data); bm.free(); return o
def mat_laine(nom, a, b):
    g = G(nom); q = g.p.inputs; g.l(g.mel(g.rampe(g.bruit(22,6,.7),.35,.65), a, b), q['Base Color']); q['Roughness'].default_value = .95; g.relief(g.bruit(45,6,.7), 1., .03); return g.m
def barillet_F():
    '''Tambour noir, seize petites flechettes au venin, deux fines sangles de cuir.'''
    tour([(3.94,.30),(3.96,.355),(4.69,.355),(4.71,.30)], M['NOIR'], (0,0,ZF), n=72, nom='tambour'); g = G('verre ampoule'); q = g.p.inputs; q['Base Color'].default_value = (.93,.98,.90,1); q['Transmission Weight'].default_value = 1; q['IOR'].default_value = 1.15; q['Roughness'].default_value = .02; ac = mat_acide('acide ampoule', .16, .50)
    pr = courbe([(.135,.02),(.145,RV*.84),(.17,RV),(.41,RV),(.45,RV*.74),(.465,RV*.55)], 5); f = globals()['flechette_'+FLECHE]()
    for k in range(NF):
        t = 2*pi*k/NF+pi/NF; b = au(3.96, rf(3.96), t); P = lambda o, a=0: pose(o, b, t, PF, a)
        P(tour(pr, g.m, n=28, nom='ampoule')); P(tour([(a, max(.003,c-.010)) for a, c in pr], ac, n=22, nom='acide ampoule')); f(P, k)
    for x in (4.145, 4.305):
        e = rf(x+.025)+RV; tour([(x,e-.004),(x+.004,e+.009),(x+.046,e+.013),(x+.05,e+.002)], M['CUIR'], (0,0,ZF), n=96, ferme=True, nom='sangle'); [sphere(.007, au(x+.025,e+.011,2*pi*k/NF), M['LAITON'], nom='rivet sangle') for k in range(NF)]
        t = pi+.39; boite(au(x+.025,e+.013,t), (.082,.014,.082), M['LAITON'], .005, (t,0,0), 'boucle'); boite(au(x+.025,e+.017,t), (.056,.014,.056), M['CUIR'], .003, (t,0,0), 'cuir boucle')
def acier_f(): return patine('acier aiguille', (.50,.50,.48), .12, nu=(.86,.86,.84))
def venin(P, a, b, r_): P(tour(courbe([(a,r_),(a+.03,r_*1.55),(a+(b-a)*.55,r_*1.35),(b-.02,r_*.5),(b,.002)],5), M['GOUTTE'], n=20, nom='venin'))
def flechette_A():
    '''Flechette anesthesiante : pompon de laine rouge, ecrou de laiton, aiguille d'acier.'''
    ai = acier_f(); la = mat_laine('laine rouge', (.16,.012,.010), (.42,.035,.022))
    def f(P, k):
        P(touffe(la, -.035, .15, .060)); P(tour([(.105,.030),(.11,RV*1.04),(.155,RV*1.04),(.16,RV*.85)], M['LAITON'], n=28, nom='culot')); P(tour([(.435,RV*.7),(.44,RV*1.04),(.50,RV*1.04),(.505,RV*.7)], M['LAITON'], n=6, nom='ecrou fleche')); P(tour([(.50,.036),(.53,.032),(.56,.020),(.60,.018)], M['LAITON'], n=24, nom='embout fleche'))
        P(tour([(.58,.0145),(.80,.0130),(.89,.002)], ai, n=20, nom='aiguille')); venin(P, .765, .90, .0135)
    return f
def flechette_B():
    '''Dard de sarbacane : bourre de kapok, tige de bois ligaturee, pointe trempee dans le curare.'''
    la = mat_laine('kapok', (.62,.55,.42), (.90,.85,.74)); bam = mat_bambou()
    def f(P, k):
        P(touffe(la, -.045, .185, .064)); P(tour([(.445,RV*.55),(.46,RV*.62),(.50,.026),(.78,.018)], bam, n=20, nom='tige'))
        for j in range(6): P(tour([(.455+j*.014,.026),(.462+j*.014,.036-j*.0015),(.469+j*.014,.026)], M['BRIN'], n=20, nom='fil dard'))
        P(tour([(.67,.021),(.68,.029),(.76,.026),(.81,.018),(.91,.002)], M['GOUTTE'], n=20, nom='pointe curare'))
    return f
def flechette_C():
    '''Flechette de bistrot : quatre plumes, corps de laiton molete, pointe d'acier.'''
    ai = acier_f(); pl = [mat_laine('plume '+n, a, b) for n, a, b in (('creme',(.50,.43,.30),(.80,.72,.54)),('bleu',(.03,.12,.12),(.06,.25,.24)))]
    def f(P, k):
        P(tour([(-.02,.010),(.13,.014)], M['LAITON'], n=16, nom='fut'))
        for i in range(4): P(profil([(-.045,.006),(-.065,.050),(-.03,.074),(.05,.066),(.125,.010)], .007, pl[i%2], 'plume', bev=.001, seg=1), i*pi/2+pi/4)
        P(tour([(.12,.016),(.125,RV*.98),(.155,RV*.98),(.16,RV*.8)], M['LAITON'], n=28, nom='culot')); q = [(.44,RV*.75),(.445,RV*.98)]
        for j in range(4): q += [(.455+j*.018,RV*(.98-.06*j)),(.459+j*.018,RV*(.82-.06*j)),(.465+j*.018,RV*(.82-.06*j)),(.469+j*.018,RV*(.95-.06*j))]
        P(tour(q+[(.545,.030),(.58,.016)], M['LAITON'], n=28, nom='mandrin')); P(tour([(.56,.0145),(.76,.0125),(.88,.0015)], ai, n=20, nom='pointe acier')); venin(P, .775, .89, .0125)
    return f
def flechette_D():
    '''Crochet de vipere monte sur une petite seringue : piston de laiton derriere, crochet d'ivoire devant.'''
    g = G('ivoire crochet'); q = g.p.inputs; g.l(degrade(g, g.bruit(9,6,.6), [(.3,(.40,.29,.15)),(.6,(.78,.70,.52)),(1,(.86,.80,.66))]), q['Base Color']); q['Roughness'].default_value = .28; q['Coat Weight'].default_value = .4
    def f(P, k):
        P(tour([(-.045,.012),(-.043,.044),(-.022,.044),(-.018,.013),(.115,.013),(.12,RV*1.04),(.155,RV*1.04),(.16,RV*.85)], M['LAITON'], n=28, nom='piston')); P(tour([(.435,RV*.7),(.44,RV*1.04),(.475,RV*1.04),(.49,.040),(.53,.036),(.535,.030)], M['LAITON'], n=28, nom='sertissage'))
        P(cable([(.50,0,0),(.60,-.026,0),(.72,-.036,0),(.82,-.022,0),(.90,.008,0)], .033, g.m, [1.0,.92,.72,.42,.05], 'crochet')); P(cable([(.80,-.0265,0),(.85,-.012,0),(.905,.010,0)], .0155, M['GOUTTE'], [1.15,.85,.08], 'venin crochet'))
    return f
def avant_s():
    '''Ampoules, cone court et vipere de bronze, tels que valides, en plus fin.'''
    global LX; LX = lambda x: XG+ECH*(x-3.84)
    def f():
        tour([(3.84,.34),(3.86,.42),(3.90,.42),(3.92,.34)], M['NOIR'], (0,0,ZF), n=72); tour([(3.90,.10),(4.80,.10)], M['NOIR'], (0,0,ZF)); M['GOUTTE'] = mat_acide(); barillet_F(); liaison(); [bpy.data.objects.remove(o) for o in list(bpy.context.scene.objects) if o.name.startswith('douille')]
    groupe(f, ECH, (3.84,0,ZF), (XG,0,0))
def flacon_s(pose, vers, e=.62, rz=0):
    '''La bonbonne a la vipere devient la calebasse de poison.'''
    global VAR; poser(pose); VAR = ''; L = mat_liquide('acide', (.70,.92,.30), 1.0/e, (.28,.66,.05), .11/e); groupe(lambda: bonbonne(L), e, tuple(P0), vers, rz)
def acier_s(nom='acier tube'): return brosse(nom, (.060,.064,.070), .30, rouille=.35)
def bague_s(x, R, l=.07, mat='LAITON'): tour([(x-l/2,R-.02),(x-l/2+.004,R+.010),(x-l/2+.014,R+.020),(x+l/2-.014,R+.020),(x+l/2-.004,R+.010),(x+l/2,R-.02)], M[mat], n=72, nom='bague tube')
def gaine_s(x0, x1, R, mat, n=22): corps([(x0,0,0),((x0+x1)/2,0,0),(x1,0,0)], lambda u, d: (R+.009*abs(math.sin(u*pi*n)),)*2, lambda u, c: (0,0,1), mat, 'gaine', n=48, pas=.006)
def poignee_s(x, R, style, e=.74):
    '''Petite platine, detente et poignee, serrees sous le tube par deux colliers.'''
    def f():
        profil([(2.46,-.46),(3.78,-.46),(3.68,-.62),(2.56,-.62)], .34, M['NOIR'], 'platine', bev=.025); pontet(3.08,-.60)
        if style == 'cuir':
            corps(AXE_P, lambda u, d: (.150+.012*abs(math.sin(u*pi*13)), .205-.045*math.sin(pi*u)+.012*abs(math.sin(u*pi*13))), lambda u, c: (-1,0,0), mat_cuir('cuir poignee'), 'poignee cuir', n=48, pas=.006); boite((2.62,0,-1.565), (.40,.32,.05), M['LAITON'], .02, (0,.12,0), 'talon')
        else:
            corps(AXE_P, lambda u, d: (.135+.035*math.sin(pi*min(1,u*1.15))**2+.02*max(0,u-.85)/.15,)*2, lambda u, c: (-1,0,0), mat_noyer('bois poignee', (.12,.055,.022), .15), 'poignee bois', n=56); tour([(0,.17),(.02,.185),(.12,.165),(.14,.14)], M['NOIR'], (2.855,0,-.72), 'Z', n=56, nom='virole')
    groupe(f, e, (2.9,0,-.46), (x,0,-R+.03)); [bague_s(x+(a-2.9)*e, R, .09, 'NOIR') for a in (2.60,3.62)]
def embouchure(x, R, mat, k=1.):
    '''Large coupe pour souffler, comme sur les vraies sarbacanes.'''
    tour([(x+a, b) for a, b in [(0,.235*k),(.015,.252*k),(.05,.250*k),(.14,.205*k),(.28,.165*k),(.46,R+.022),(.52,R+.040),(.60,R+.040),(.64,R+.015),(.64,.04),(.12,.05),(.04,.17*k)]], mat, n=96, ferme=True, nom='embouchure')
def raccord(q, R=.042):
    cable(q, R, M['CUIVRE'], nom='tuyau')
    for a, b in ((q[0],q[1]),(q[-1],q[-2])): d = (Vector(b)-Vector(a)).normalized(); o = tour([(-.03,R*1.5),(.0,R*1.75),(.06,R*1.75),(.08,R*1.4)], M['LAITON'], a, n=6, nom='ecrou'); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('X','Z')
def sangle_s(x, zc, yc, rb, R, mat):
    q = [(x,0,R+.022),(x,R*.85,R*.62),(x,R+.022,0),(x,R*.75,-R*.75),(x,yc*.45,-rb*.86+zc*.6),(x,yc,zc-rb),(x,yc-rb*.72,zc-rb*.70),(x,yc-rb,zc),(x,yc-rb*.70,zc+rb*.72),(x,yc,zc+rb),(x,yc*.42,rb*.80+zc*.6)]
    for k in (-1,0,1): cable([(a+k*.020,b,c) for a, b, c in q], .017, mat, nom='sangle', cyc=True, res=8)
def sarbacane_A():
    '''Tube d'acier gaine de cuir, le reservoir de cuivre devient la poche d'air.'''
    R = .135; cu = mat_cuir('cuir gaine'); flacon_s('C', (3.50,-.53,-.04)); tour([(.55,R),(XG,R)], acier_s(), n=64, nom='tube'); embouchure(0, R, M['LAITON'])
    gaine_s(.86, 1.72, R+.018, cu); [bague_s(x, R+.012) for x in (.84,1.74)]; groupe(corps_B, .52, (2.99,0,-.10), (4.16,0,0)); poignee_s(2.30, R, 'cuir')
    raccord([(3.55,-.53,-.055),(3.68,-.53,-.08),(3.82,-.46,-.04),(3.90,-.30,.0),(3.94,-.16,.0)]); [sangle_s(x, .10, -.53, .345, R, M['CUIR']) for x in (2.93,)]
def mat_bambou():
    g = G('bambou'); t = g.bruit(3,7,.65,(.5,7,7)); f = g.bruit(12,5,.7,(.25,16,16)); c = g.mel(g.rampe(t,.3,.7), (.245,.140,.045), (.105,.052,.016)); c = g.mel(g.op('MULTIPLY', g.rampe(f,.55,.70), .6), c, (.06,.028,.010)); c = g.mel(g.op('MULTIPLY', g.rampe(g.bruit(1.6,6,.7),.46,.62), .82), c, (.040,.019,.009)); c = g.mel(g.op('MULTIPLY', g.rampe(g.creux(.12),.1,.5), .85), c, (.03,.014,.007))
    g.l(c, g.p.inputs['Base Color']); g.l(g.rampe(f,.3,.7,.30,.52), g.p.inputs['Roughness']); g.p.inputs['Coat Weight'].default_value = .08; g.relief(g.op('SUBTRACT', 1., g.rampe(f,.5,.72)), .45, .016); return g.m
def sarbacane_B():
    '''Bambou et cordes : la plus proche d'une vraie sarbacane, la bonbonne pend comme une calebasse.'''
    R = .150; flacon_s('PEND', (3.86,0,-.50)); q = [(.50,R)]; n_ = [1.22,2.02,2.92,3.76,4.50]
    for k, x in enumerate(n_): q += [(x-.40,R-.006),(x-.07,R),(x-.030,R+.016),(x-.012,R+.024),(x-.002,R+.004),(x+.010,R+.004),(x+.022,R+.017),(x+.06,R)]
    tour(q+[(XG,R)], mat_bambou(), n=72, nom='bambou'); embouchure(0, R, mat_noyer('bois embouchure', (.10,.042,.016), .5), 1.08); poignee_s(2.42, R, 'bois')
    for x, n in ((.70,9),(1.62,5),(3.30,5),(4.12,5),(4.68,6)): [tore(R+.012, .0135, M['BRIN'], (x+k*.026,0,0), (0,random.uniform(-.03,.03),0), 'ligature') for k in range(n)]
    raccord([(3.86,0,-.47),(3.87,0,-.36),(3.88,0,-.22),(3.88,0,-.13)], .050)
    for xh, q_ in ((3.36,-1),(3.36,1),(4.18,-1),(4.18,1)): z = -.84; a = (xh, q_*(R+.02), -.02); b = (3.72+(.20 if xh > 3.8 else -.24), q_*.23, z); cable([(xh,0,R+.03),a,(a[0]*.55+b[0]*.45,q_*.25,(a[2]+z)/2-.03),b], .014, M['BRIN'], nom='ficelle', res=8)
def sarbacane_C():
    '''Canne de souffleur de verre : fin tube d'acier, manchon de bois, une chambre de verre ou passe l'acide.'''
    R = .100; ac = acier_s(); flacon_s('C', (3.30,-.53,-.04)); tour([(.30,R),(XG,R)], ac, n=64, nom='tube'); tour([(0,.115),(.012,.128),(.09,.132),(.20,.118),(.36,.102),(.36,.04),(.03,.05)], M['LAITON'], n=72, ferme=True, nom='embouchure')
    corps([(.80,0,0),(1.3,0,0),(1.84,0,0)], lambda u, d: (.128+.030*math.sin(pi*u)-.012*math.sin(pi*u)**8,)*2, lambda u, c: (0,0,1), mat_noyer('bois manchon', (.12,.055,.022), .3), 'manchon', n=56); [bague_s(x, .125, .08, 'NOIR') for x in (.80,1.84)]; poignee_s(2.30, R, 'bois')
    tour([(3.62,.165),(4.62,.165)], mat_liquide('acide tube', (.55,.92,.25), 2.2, (.24,.66,.03), .55), n=72, nom='acide tube'); tour([(3.60,.205),(4.64,.205),(4.64,.182),(3.60,.182)], verre_teinte('verre tube', (.86,.94,.86)), n=96, ferme=True, nom='chambre de verre')
    for x0, x1 in ((3.46,3.64),(4.60,4.78)): tour([(x0,.12),(x0+.01,.19),(x0+.03,.225),(x1-.03,.225),(x1-.01,.21),(x1,.12)], M['LAITON'], n=80, nom='ferrure')
    [bague_s(x, .200, .05) for x in (3.95,4.28)]; raccord([(3.35,-.53,-.055),(3.46,-.52,-.07),(3.55,-.42,-.03),(3.55,-.28,.0),(3.55,-.17,.0)]); sangle_s(2.73, .10, -.53, .345, R, M['CUIR'])
PLACE = 'D'          # VALIDE : D, debout goulot en haut, mais a DROITE de l'arme (a gauche dans arme-v17-place-bouteille.py) ; ou mettre la bouteille pour que le joueur voie la vipere : A flanc gauche, B debout goulot en bas, C couchee dessus, D debout a gauche
def bouteille_origine():
    flacon_s('C', (3.50,-.70,-.04)); raccord([(3.55,-.70,-.055),(3.70,-.70,-.08),(3.84,-.60,-.02),(3.88,-.36,.02),(3.90,-.12,.02)]); [boite((x,-.27,.05), (.09,.40,.07), M['NOIR'], .02, nom='console') for x in (2.90,3.08)]
def bouteille_A(): cote_joueur(bouteille_origine, 3.71)          # meme montage, demi-tour : passe a gauche, le verre vers le joueur
def bouteille_B():
    '''Debout sur le tube, goulot en bas : le poison descend tout seul.'''
    flacon_s('HAUT', (3.71,0,.27), rz=235); raccord([(3.71,0,.24),(3.71,0,.19),(3.71,0,.12)], .050); boite((3.71,0,.115), (.24,.17,.07), M['NOIR'], .015, nom='selle'); [bague_s(x, .118, .06, 'NOIR') for x in (3.60,3.82)]
def bouteille_C():
    '''Couchee sur le dessus, goulot vers le joueur.'''
    flacon_s('C', (3.60,0,.52), rz=180); raccord([(3.55,0,.505),(3.42,0,.47),(3.36,0,.36),(3.37,0,.22),(3.40,0,.10)]); boite((4.02,0,.215), (.12,.12,.25), M['NOIR'], .02, nom='selle'); bague_s(4.02, .118, .14, 'NOIR'); bague_s(3.40, .118, .08)
def bouteille_D():
    '''Debout a droite, goulot en haut, comme une vraie dame-jeanne : le joueur voit la vipere par-dessus le tube.'''
    flacon_s('BAS', (4.22,-.68,.46), rz=210); raccord([(4.22,-.68,.49),(4.23,-.67,.60),(4.33,-.52,.67),(4.47,-.24,.55),(4.53,-.04,.31),(4.54,0,.10)]); [boite((x,-.205,-.02), (.08,.25,.07), M['NOIR'], .02, nom='console') for x in (4.15,4.31)]; cable([(4.22+.348*math.cos(math.radians(t)), -.68+.348*math.sin(math.radians(t)), -.02) for t in range(20,161,14)], .030, M['NOIR'], nom='berceau'); bague_s(4.26, .118, .26, 'NOIR'); bague_s(4.54, .118, .08)
# ---- derniere partie : gravures et usure du tube. A vigne de laiton, B ronge par l'acide, C damas, D ecailles lumineuses
FINITION = 'D'          # VALIDE : ecailles lumineuses
def brut(g, o, a, b=None):
    '''Calcul sans limite 0-1, contrairement a g.op.'''
    m = g.n('ShaderNodeMath', operation=o)
    for i, v in enumerate((a, b)):
        if v is None: continue
        if isinstance(v, (int, float)): m.inputs[i].default_value = v
        else: g.l(v, m.inputs[i])
    return m.outputs[0]
def tour_de_tube(g): return brut(g, 'DIVIDE', brut(g, 'ARCTAN2', axe(g,2), axe(g,1)), 2*pi)          # 0 a 1 autour de l'axe
def tube_A(R):
    '''Rinceaux de vigne en laiton, incrustes comme sur un beau fusil de chasse francais.'''
    tour([(.50,R),(XG,R)], acier_s(), n=64, nom='tube'); la = brosse('laiton incruste', (.50,.31,.10), .26, rouille=.1); r0 = R+.0005; P = lambda x, w: (x, r0*math.cos(w/R), r0*math.sin(w/R)); vs, fs = [], []
    nerv = []; CT = [(0,1.12),(14,.80),(27,.50),(38,.70),(50,.98),(63,.72),(78,.44),(92,.58),(106,.76),(125,.60),(145,.58),(163,.50),(180,.08)]          # contour d'une feuille de vigne, en degres depuis la pointe
    def contour(h): return next(b+(d-b)*(h-a)/(c-a) for (a, b), (c, d) in zip(CT, CT[1:]) if h <= c+1e-6)
    def feuille(x, w, a, t):
        i0 = len(vs); n = 78; vs.append(P(x,w)); co, si = math.cos(a), math.sin(a)
        for i in range(n):
            f = 2*pi*i/n; h = abs(((f+pi) % (2*pi))-pi); rr = t*(contour(math.degrees(h))+.03*math.cos(26*f)); u, v = rr*math.cos(f), rr*math.sin(f); X = Vector(P(x+u*co-v*si, w+u*si+v*co)); vs.append((X.x, X.y*1.022, X.z*1.022))
        fs.extend((i0, i0+1+i, i0+1+(i+1)%n) for i in range(n))
        for h in (-1.85,-.87,0,.87,1.85): nerv.append((x,w,a+h,t))
    for b in range(3):
        w0 = R*(2*pi*b/3+.4); tige = lambda x: w0+.052*math.sin(x*5.6+b*2.1); cable([P(.72+k*.03, tige(.72+k*.03)) for k in range(138)], .0062, la, nom='rinceau', res=3)
        for k in range(14):
            x = .86+k*.29; q = 1 if k % 2 else -1; w = tige(x); a0 = q*1.0
            pts = [P(x+(.012+.050*(1-i/22))*math.cos(a0-q*i*.42)+.060, w+q*.066+(.012+.050*(1-i/22))*math.sin(a0-q*i*.42)) for i in range(23)]; cable([P(x-.02,w)]+pts, .0050, la, [1]*18+[.8]*6, 'vrille', res=3); feuille(x+.150, tige(x+.150)-q*.046, -q*.75, .056)
    me = bpy.data.meshes.new('feuilles'); me.from_pydata([tuple(v) for v in vs], [], fs); o = lier(me, 'feuilles de vigne', la)
    for x, w, a, t in nerv: cable([(X.x, X.y*1.026, X.z*1.026) for X in [Vector(P(x+k*t*.74*math.cos(a), w+k*t*.74*math.sin(a))) for k in (0,.35,.7,1)]], .0015, M['NOIR'], [1,.9,.7,.3], 'nervure', res=2)
    return M['LAITON']
def tube_B(R):
    '''L'acide a coule : crateres, metal a vif au bord, venin qui luit encore au fond.'''
    g = reprendre(acier_s()); c0 = g.p.inputs['Base Color'].links[0].from_socket; h0 = g.bruit(6,8,.7); av = g.rampe(axe(g,0), .9, 4.6, .0, .055)
    n1 = g.op('ADD', g.op('ADD', g.op('MULTIPLY', g.bruit(7.5,6,.60,(.60,1,1)), .75), g.op('MULTIPLY', h0, .25)), av); trou = g.rampe(n1, .575, .605); fond = g.op('MULTIPLY', g.rampe(n1, .640, .715), g.rampe(g.bruit(24,5,.7), .36, .58)); bord = g.op('MULTIPLY', g.rampe(n1, .545, .575), g.op('SUBTRACT', 1., trou))
    c = g.mel(bord, c0, (.62,.60,.52)); c = g.mel(trou, c, g.mel(g.rampe(g.bruit(18,6,.7), .4, .6), (.022,.024,.014), (.075,.085,.030))); c = g.mel(fond, c, (.10,.36,.015)); g.l(c, g.p.inputs['Base Color'])
    g.p.inputs['Emission Color'].default_value = (.24,.80,.03,1); k = g.n('ShaderNodeMath', operation='MULTIPLY'); g.l(fond, k.inputs[0]); k.inputs[1].default_value = .55; g.l(k.outputs[0], g.p.inputs['Emission Strength'])
    g.l(g.op('ADD', g.rampe(trou, 0, 1, .28, .62), g.op('MULTIPLY', h0, .1)), g.p.inputs['Roughness']); g.relief(g.op('SUBTRACT', 1., g.op('ADD', g.op('MULTIPLY', trou, .7), g.op('MULTIPLY', fond, .3))), 1., .022); tour([(.50,R),(XG,R)], g.m, n=64, nom='tube')
    for x, t, L_ in ((4.66,-.4,.16),(3.95,-1.2,.13),(2.62,-1.0,.10)): cable([(x+.02*k, (R+.004)*math.cos(t-.28*k), (R+.004)*math.sin(t-.28*k)) for k in range(6)], .011, M['GOUTTE'], [.5,.8,.9,1,1.2,1.9], 'coulure')
    return patine('laiton ronge', (.42,.25,.075), 1.6, nu=(.88,.66,.32))
def tube_C(R):
    '''Canon damas : bandes d'acier torsadees, puis revelees a l'acide.'''
    g = G('acier damas'); t = tour_de_tube(g); x = axe(g,0); d = brut(g, 'MULTIPLY', g.bruit(5.5,3,.5,(.8,1,1)), 9.); d2 = brut(g, 'MULTIPLY', g.bruit(16,3,.5), 2.2)
    ph = brut(g, 'ADD', brut(g, 'ADD', brut(g, 'MULTIPLY', x, 2.), brut(g, 'MULTIPLY', t, 2.)), brut(g, 'ADD', d, d2)); tri = brut(g, 'PINGPONG', ph, .5); f = g.rampe(tri, .12, .36); bande = brut(g, 'PINGPONG', brut(g, 'ADD', brut(g, 'MULTIPLY', x, 3.4), t), .5); joint = g.rampe(bande, .0, .035, 1, 0)
    c = g.mel(f, (.050,.050,.052), (.30,.295,.28)); c = g.mel(g.op('MULTIPLY', joint, .8), c, (.02,.02,.02)); c = g.mel(g.op('MULTIPLY', g.rampe(g.bruit(2.6,8,.7), .54, .68), .55), c, (.12,.075,.035)); g.l(c, g.p.inputs['Base Color']); g.p.inputs['Metallic'].default_value = .95
    g.l(g.rampe(f, 0, 1, .52, .26), g.p.inputs['Roughness']); g.relief(g.op('ADD', g.op('MULTIPLY', f, .8), g.op('MULTIPLY', g.op('SUBTRACT', 1., joint), .2)), .16, .004); tour([(.50,R),(XG,R)], g.m, n=64, nom='tube'); return M['LAITON']
def tube_D(R):
    '''Camouflage special : ecailles de serpent gravees, le venin circule dans les traits.'''
    g = reprendre(acier_s()); t = tour_de_tube(g); x = brut(g, 'MULTIPLY', axe(g,0), 7.); K = 6.; w = brut(g, 'MULTIPLY', brut(g, 'SUBTRACT', g.bruit(11,3,.5), .5), .10)
    a = brut(g, 'PINGPONG', brut(g, 'ADD', brut(g, 'ADD', x, brut(g, 'MULTIPLY', t, K)), w), .5); b = brut(g, 'PINGPONG', brut(g, 'ADD', brut(g, 'SUBTRACT', x, brut(g, 'MULTIPLY', t, K)), w), .5); m = brut(g, 'MINIMUM', a, b); trait = g.rampe(m, .022, .042, 1, 0); halo = g.rampe(m, .02, .24, 1, 0)
    vie = g.op('ADD', g.op('POWER', g.rampe(g.bruit(2.6,4,.6), .42, .66), 1.6), .02); av = g.rampe(axe(g,0), .6, 4.6, .25, 1); f = g.op('MULTIPLY', g.op('MULTIPLY', trait, vie), av); c0 = g.p.inputs['Base Color'].links[0].from_socket; c = g.mel(g.rampe(m, .04, .34), (.014,.020,.014), (.13,.125,.095)); c = g.mel(g.op('MULTIPLY', g.rampe(g.bruit(7,7,.7), .52, .64), .6), c, (.045,.12,.085)); c = g.mel(trait, c, (.008,.016,.005)); c = g.mel(f, c, (.16,.60,.03)); g.l(c, g.p.inputs['Base Color'])
    g.p.inputs['Emission Color'].default_value = (.24,.85,.03,1); k = g.n('ShaderNodeMath', operation='MULTIPLY'); g.l(g.op('ADD', f, g.op('MULTIPLY', g.op('MULTIPLY', halo, vie), .035)), k.inputs[0]); k.inputs[1].default_value = 2.2; g.l(k.outputs[0], g.p.inputs['Emission Strength'])
    g.relief(g.op('ADD', g.op('MULTIPLY', g.rampe(m, .02, .10), .45), g.op('MULTIPLY', g.rampe(m, .05, .5), .55)), 1., .035); tour([(.50,R),(XG,R)], g.m, n=64, nom='tube'); return M['LAITON']
def sarbacane_D():
    '''La vipere de bronze s'enroule sur tout le tube, sa tete est la bouche.'''
    R = .115; globals()['bouteille_'+PLACE](); embouchure(0, R, globals()['tube_'+FINITION](R))          # sans poignee ni detente : demande de l'utilisateur
    ep = lambda u: .022+.088*min(1,u*1.5)**.8; q = []; N = 90
    for i in range(N+1):
        u = i/N; x = .78+4.10*u; a = pi/2+7*pi*u; rr = (R+ep(u)*.90)*(1-.62*max(0,(u-.91)/.09)); q.append((x, rr*math.cos(a), rr*math.sin(a)))
    corps(q, lambda u, d: (ep(u)*1.08, ep(u)*.95), lambda u, c: (0,c.y,c.z), mat_bronze_ecailles(26., 3.2), 'corps vipere', n=30, pas=.012)
def p55S():
    matieres_pro(BRIN=bois('brin osier',(.21,.115,.042)), OLIVE=peinture('olive militaire', (.10,.115,.042), (.26,.08,.035), rouille=1.), GRIP=cuir_grain('poignee cuir', (.11,.05,.022)), ACIER=patine('acier ronge acide', (.13,.14,.13), .85, 0, (.16,.42,.10), nu=(.55,.55,.5)), LAITON=patine('laiton verdi', (.46,.27,.08), .8, nu=(.88,.66,.32)))
    M['GOUTTE'] = lum('goutte', TEINTE[ACIDE], 1.1); globals()['sarbacane_'+SARBA](); avant_s()

def ecarter(dx):
    """Variante D : tout l'avant recule pour laisser la place a la bonbonne."""
    bpy.context.view_layer.update(); garde = ('verre bonbonne','liquide bonbonne','brin','montant','bord tresse','arceau','anneau','cercle','bride','boulon','entonnoir','cire','coulure de cire','flasque','barre')
    for o in list(bpy.context.scene.objects):
        if o.name.split('.')[0] in garde: continue
        if min((o.matrix_world @ Vector(c)).x for c in o.bound_box) > 3.84: o.location.x += dx

def finir():
    '''Éclairs affinés, flamme en dégradé du jaune au rouge.'''
    fl = G('flamme'); t = fl.op('ADD', fl.rampe(axe(fl,0), 7.28, 7.95, 0, .85), fl.op('MULTIPLY', fl.bruit(7,6), .15)); c = degrade(fl, t, [(0,(1,.75,.30)),(.25,(1,.42,.04)),(.6,(1,.14,.005)),(1,(.45,.02,.0))])
    fl.l(c, fl.p.inputs['Base Color']); fl.l(c, fl.p.inputs['Emission Color']); fl.p.inputs['Emission Strength'].default_value = 1.1
    for o in bpy.context.scene.objects:
        if o.name.startswith('eclair'): o.data.bevel_depth *= .55
        if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name == 'feu': o.data.materials[0] = fl.m
F, B, H = (.10,-1,.12), (.75,-1,.22), (-.25,-1,.40)          # directions de camera : face, bouche, dessus arriere
DET = [((5.62,-.05,-.04),(-.10,-1,.24),4.7),((2.55,.0,.02),(-.28,1,.42),5.6),((4.25,-.52,.10),(-.80,.50,.46),4.2),((3.25,.0,-.02),(-.28,1,.50),6.6),((1.95,0,-.48),(-.22,1,.24),8.7)]          # gros plans : point vise, direction, distance
def mesurer(sortie):
    '''Vue 'mesure' : nom des pieces, nombre d'objets, triangles et place dans la scene, sans rendu.'''
    bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); T_ = {}
    for o in bpy.context.scene.objects:
        n = o.name.split('.')[0]; t = 0; pts = [o.matrix_world.translation]
        if o.type in ('MESH','CURVE','FONT'): e = o.evaluated_get(dg); m = e.to_mesh(); m.calc_loop_triangles(); t = len(m.loop_triangles); pts = [e.matrix_world @ v.co for v in m.vertices] or pts; e.to_mesh_clear()
        d = T_.setdefault((n, o.type), [0,0,[1e9]*3,[-1e9]*3]); d[0] += 1; d[1] += t
        for i in range(3): d[2][i] = min(d[2][i], min(q[i] for q in pts)); d[3][i] = max(d[3][i], max(q[i] for q in pts))
    with open(sortie, 'w', encoding='utf-8') as f:
        f.write('total objets %d triangles %d\n' % (sum(d[0] for d in T_.values()), sum(d[1] for d in T_.values())))
        for (n, ty), d in sorted(T_.items(), key=lambda k: k[1][2][0]): f.write('%-22s %-6s n=%-3d tri=%-7d x %.2f..%.2f  y %.2f..%.2f  z %.2f..%.2f\n' % (n, ty, d[0], d[1], d[2][0], d[3][0], d[2][1], d[3][1], d[2][2], d[3][2]))
if __name__ == '__main__':
    dossier, larg, ech, vues = sys.argv[sys.argv.index('--')+1:][:4]; vues = vues.split(','); larg = int(larg); t = time.time()
    try:
        choix = [v for v in 'ABCD' if any(n in vues for n in ('gros'+v,'arme'+v,'joueur'+v,'dos'+v))]          # planche de 4 variantes de la partie en cours
        for v in choix or [FINITION]:
            random.seed(617); vide(); FINITION = v; p55S(); finir()
            if 'mesure' in vues: mesurer(os.path.join(dossier, 'pieces.txt'))
            cible, cam, foc = cadrer(); cc, cb, fb = cadrer((-5.5,11,4.2)); V_ = []; gros = lambda i, n: (Vector(DET[i][0])+Vector(DET[i][1]).normalized()*DET[i][2], 72, os.path.join(dossier, n+'.png'), DET[i][0])
            V_ += [(cam, foc, os.path.join(dossier, n+'.png')) for n in vues if n == 'arme'+v or (n == 'hero' and v == (choix or [FINITION])[0])]
            V_ += [gros(i, 'd%d'%(i+1)) for i in range(3) if 'd%d'%(i+1) in vues and v == (choix or [FINITION])[0]]+([gros(1, 'gros'+v)] if 'gros'+v in vues else [])+([(cb, fb, os.path.join(dossier, 'dos'+v+'.png'), tuple(cc))] if 'dos'+v in vues else [])
            V_ += [(Vector((1.6,1.12,1.18)), 24, os.path.join(dossier, n+'.png'), (8,.86,.0), 'net') for n in vues if n == 'joueur'+v or (n == 'fps' and v == (choix or [FINITION])[0])]
            studio(cible, V_, int(ech), (larg, larg*9//16)); print('ARME 55C', v, 'ok %.0f s' % (time.time()-t), 'objets', len(bpy.context.scene.objects), flush=True)
    except Exception: print('ECHEC', flush=True); traceback.print_exc(); sys.stderr.flush(); sys.exit(1)
