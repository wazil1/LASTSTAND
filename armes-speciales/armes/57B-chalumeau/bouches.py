# 57B, partie 2 : quatre bouches au choix sur la silhouette validee (sE). Vues : bA, bB, bC, bD (gros plan) et bAh... (arme entiere).
import silhouettes as S
from silhouettes import *
from textures import _ecrit, _face

def P(r, a, z): return (r*math.cos(a), z+r*math.sin(a))
def effile(o, x0, x1, k0, k1):
    """Affine une piece en largeur (y) de x0 a x1."""
    for v in o.data.vertices: t = min(1, max(0, (v.co.x-x0)/(x1-x0))); v.co.y *= k0+(k1-k0)*t
def chaud(m, x0, x1, force=3):
    '''Pointe rougie au feu, degrade lisse.'''
    g = rouvrir(m); e = g.op('POWER', g.op('MULTIPLY', g.rampe(axe(g,0), x0, x1), g.rampe(g.bruit(5,5), .25, .65, .55, 1)), 2.2); g.l(degrade(g, e, [(0,(0,0,0)),(.35,(.35,.012,0)),(.75,(1,.12,.004)),(1,(1,.36,.04))]), g.p.inputs['Emission Color']); g.p.inputs['Emission Strength'].default_value = force; return m
def oriente(o, d): o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(d).normalized().to_track_quat('X','Z'); return o
def bec(p, d, r=.10, L=.30, dard=.34):
    """Buse de chalumeau en laiton avec son petit dard bleu, dans la direction d."""
    oriente(tour([(-.10,r*.95),(L*.35,r*.95),(L*.42,r*.8),(L*.9,r*.62),(L,r*.5)], M['LAITON'], p, n=32, nom='bec'), d); oriente(tour([(-.12,r*1.15),(.0,r*1.15)], M['LAITON'], p, n=6), d)
    q = Vector(p)+Vector(d).normalized()*(L-.003); oriente(tour([(0,r*.34),(.006,r*.34)], M['VIDE'], q, n=20), d)
    if dard: oriente(tour(courbe([(0,r*.20),(.04,r*.30),(dard*.45,r*.20),(dard,.002)]), M['DARD'], q, n=20, nom='dard'), d)
def fond(m, z):
    """Fond du tambour : grille sombre sur la braise, sept becs."""
    tour([(-.42,.55),(-.38,.55)], M['FLASH'], (m,0,z)); ecran_ = [boite((m-.30,0,z), (.05,1.10,.055), M['NOIR'], .012, (a,0,0)) for a in [k*pi/5 for k in range(5)]]; tore(.30, .035, M['NOIR'], (m-.29,0,z))
def collet(m, z, R=.80):
    tour([(-.02,.60),(-.02,.74),(.03,R),(.16,R),(.19,R-.04),(.28,R-.04),(.31,R),(.40,R),(.45,R-.08),(.45,.60)], M['NOIR'], (m,0,z), ferme=True, n=72, nom='collet')
    for k in range(12): y, h = P(R-.045, 2*pi*k/12+.13, z); o = tour([(-.05,.032),(.05,.032)], M['VIF'], (m+.235,y,h), n=6, nom='boulon')
    cordon(m-.02, .735, 0, z, .024)

# ---------- A : la couronne de crocs ----------
def bA(m, z):
    collet(m, z); fond(m, z); [bec((m-.18,*P(.33,2*pi*k/6,z)), (1,0,0), .10, .30) for k in range(6)]; bec((m-.20,0,z), (1,0,0), .15, .40, .5)
    for k in range(9):
        L, q = (1.12, .30) if k%3 == 0 else (.80, .46); a = 2*pi*k/9+pi/2; c = m+.05
        p = lisse([(c,.74),(c+.02,.90),(c+.30,1.00),(c+L*.70,.92),(c+L,.70),(c+L*1.06,q),(c+L*.90,.62),(c+L*.62,.76),(c+.32,.80),(c+.12,.74)], 6)
        o = profil(p, .20, M['CROC'], 'croc', bev=.028); effile(o, c+.2, c+L*1.02, 1.15, .22); o.matrix_world = Matrix.Translation((0,0,z)) @ Matrix.Rotation(a, 4, 'X')
        y, h = P(.985, a-pi/2 if False else a+pi/2, z)
        for dx in (.10,.26): v = Vector((0, -math.sin(a), math.cos(a))); oriente(tour([(-.02,.040),(.035,.036),(.05,.02)], M['VIF'], Vector((c+dx,0,z))+v*(.915 if dx < .2 else .965), n=18, nom='rivet'), v)

# ---------- B : la gueule ----------
def machoire(m, z, s):
    """Demi-coque articulee ; s = 1 en haut, -1 en bas."""
    prof = [(-.10,.80),(.10,.86),(.42,.88),(.74,.80),(.95,.66)]; prof = courbe(prof, 4); n = 40; bm = bmesh.new(); A = [.10+(pi-.20)*k/n for k in range(n+1)]
    V_ = [[bm.verts.new((x, r*math.cos(a), s*r*math.sin(a)*(1.0 if s > 0 else .92))) for a in A] for x, r in prof]
    for i in range(len(prof)-1):
        for k in range(n): bm.faces.new((V_[i][k], V_[i][k+1], V_[i+1][k+1], V_[i+1][k]))
    o = depuis_bm(bm, 'machoire', M['NOIR']); q = o.modifiers.new('ep','SOLIDIFY'); q.thickness = .09; q.offset = 0; b = o.modifiers.new('b','BEVEL'); b.width = .018; b.segments = 2; b.limit_method = 'ANGLE'
    f = 1.0 if s > 0 else .92
    for k in range(7):                                      # grandes dents du bord avant, plus longues aux canines
        a = .34+(pi-.68)*k/6; c = Vector((.90, .60*math.cos(a), s*f*.60*math.sin(a))); L = .56 if k in (1,5) else .36
        oriente(tour([(-.10,.080),(L*.3,.072),(L*.75,.036),(L,.003)], M['DENT'], c, n=5, nom='dent'), (.75, -math.cos(a)*.45, -s*(.45+.35*math.sin(a))))
    for y in (-1,1):                                        # petites dents sur les cotes
        for k in range(4): oriente(tour([(-.05,.055),(.06,.046),(.20,.003)], M['DENT'], (.24+k*.18, y*(.86-.02*k), s*.10), n=5, nom='dent'), (.25,-y*.15,-s))
    soudure([(.94, .69*math.cos(a), s*f*.69*math.sin(a)) for a in A], .020)
    for r in ((.25,.885),(.55,.875)):
        for k in range(7): a = .45+(pi-.90)*k/6; v = Vector((0,math.cos(a),s*f*math.sin(a))); oriente(tour([(-.02,.034),(.03,.030),(.042,.016)], M['VIF'], Vector((r[0],0,0))+v*(r[1]+.012), n=16, nom='rivet'), v)
    if s > 0:                                               # deux fentes rougeoyantes, comme des yeux
        for y in (-1,1):
            for j in range(2): a = pi/2+y*.62; oriente(boite((.30+j*.15, .885*math.cos(a), .885*math.sin(a)), (.05,.26,.09), M['FLASH'], .012, nom='ouie'), (1,0,0)).rotation_quaternion = Matrix.Rotation(a-pi/2, 3, 'X').to_quaternion()
def bB(m, z):
    collet(m-.10, z, .77); fond(m, z); [bec((m-.18,*P(.33,2*pi*k/6,z)), (1,0,0), .10, .30) for k in range(6)]; bec((m-.20,0,z), (1,0,0), .15, .40, .5)
    for s in (1,-1): deplacer(lambda: machoire(m, z, s), Matrix.Translation((m+.22,0,z)) @ Matrix.Rotation(-s*.27, 4, 'Y'))
    for y in (-1,1):
        o = tour([(-.03,.24),(.06,.24),(.09,.20)], M['ACIER'], (m+.20,y*.86,z), n=40, nom='charniere'); _face(o, y); boulon(m+.20, y*.95, z, .085)
        for s in (1,-1): boite((m-.32,y*.76,z+s*.30), (.12,.16,.13), M['NOIR'], .02, nom='ancre'); ressort((m-.30,y*.80,z+s*.30), (m+.62,y*.80,z+s*.56), .055, .016, 9, 'VIF')

# ---------- C : le bruleur ----------
def bC(m, z):
    tour([(-.05,.60),(-.05,.80),(.02,.92),(.20,.92),(.26,.86),(.26,.76),(.14,.70),(.14,.60)], M['NOIR'], (m,0,z), ferme=True, n=80, nom='bride'); cordon(m-.05, .79, 0, z, .024)
    for k in range(12): t = 2*pi*k/12+.26; y, h = P(.835, t, z); tour([(0,.062),(.03,.062),(.04,.05)], M['ACIER'], (m+.235,y,h), n=24); tour([(.02,.044),(.085,.044),(.095,.036)], M['VIF'], (m+.235,y,h), n=6, nom='boulon')
    tour([(-.16,.61),(-.12,.61)], M['FER'], (m,0,z)); [boite((m-.04,0,z), (.12,1.16,.12), M['LAITON'], .025, (a,0,0)) for a in (pi/4,-pi/4)]
    for R, e, n in ((.54,.062,20),(.33,.058,12)):
        tour([(-.09,R-e),(-.09,R+e),(.09,R+e),(.13,R+e*.6),(.13,R-e*.6),(.09,R-e)], M['LAITON'], (m,0,z), ferme=True, n=80, nom='couronne')
        for k in range(n): y, h = P(R, 2*pi*k/n, z); tour([(0,.021),(.004,.021)], M['VIDE'], (m+.129,y,h), n=14); tour(courbe([(0,.014),(.03,.024),(.12,.017),(.24,.001)]), M['DARD'], (m+.132,y,h), n=12, nom='dard')
    tour([(-.10,.17),(.10,.17),(.18,.12),(.20,.05)], M['LAITON'], (m,0,z), n=48, nom='chapeau'); tour(courbe([(0,.03),(.06,.05),(.30,.03),(.62,.002)]), M['DARD'], (m+.20,0,z), n=20, nom='dard')
    for k in range(6):                                      # la grille en fonte de la cuisiniere
        p = [(m+.18,.96),(m+.46,1.0),(m+.60,.95),(m+.66,.84),(m+.66,.46),(m+.58,.40),(m+.52,.46),(m+.52,.76),(m+.44,.84),(m+.18,.82)]
        o = profil(p, .13, M['FER'], 'grille', bev=.028); o.matrix_world = Matrix.Translation((0,0,z)) @ Matrix.Rotation(2*pi*k/6, 4, 'X')
    tore(.80, .038, M['FER'], (m+.60,0,z))

# ---------- D : les six chalumeaux ----------
def bD(m, z):
    collet(m, z, .80); fond(m, z); C = Vector((m+1.62,0,z))
    for k in range(6):
        a = 2*pi*k/6+pi/6; u = Vector((0,math.cos(a),math.sin(a))); O = Vector((m,0,z)); f = lambda x, r: tuple(O+Vector((x,0,0))+u*r)
        cable([f(-.62,.66),f(-.40,.84),f(-.05,.93),f(.35,.97),f(.68,.84),f(.90,.62)], .068, M['COUDE'], nom='lance'); d = C-Vector(f(.92,.58)); bec(f(.90,.61), d, .115, .34, .36)
        for x, r in ((.02,.935),(.36,.968)): oriente(tour([(-.05,.10),(.05,.10)], M['LAITON'], f(x,r), n=6, nom='ecrou'), (1,0,0))
        o = boite((0,0,0), (.10,.12,.30), M['NOIR'], .02, nom='patte'); o.matrix_world = Matrix.Translation(f(.14,.84)) @ Matrix.Rotation(a-pi/2, 4, 'X')
    tore(.80, .045, M['NOIR'], (m+.60,0,z)); bec((m-.20,0,z), (1,0,0), .20, .52, 0); sphere(.055, tuple(C-Vector((.10,0,0))), M['COEUR']); oriente(tour(courbe([(-.05,.004),(.0,.045),(.10,.05),(.34,.03),(.70,.002)]), M['DARD'], tuple(C-Vector((.10,0,0))), n=24, nom='dard'), (1,0,0))

NOMS = dict(bA=bA, bB=bB, bC=bC, bD=bD)
def construire(n):
    mat57(); M['ACIER2'] = brosse('acier brule', (.13,.125,.12), .4, rouille=.7); m = 4.98+1.83
    M['CROC'] = braise(fonte('croc forge', (.06,.058,.058), rouille=.35, nu=(.45,.44,.42)), m+.55, m+1.40, 4, 6); M['FER'] = fonte('fer de grille', (.075,.072,.07), rouille=.8, nu=(.5,.48,.45)); M['DENT'] = chaud(brosse('dent', (.30,.29,.27), .34, rouille=.8), m+.75, m+1.75); M['COUDE'] = bleui('lance cuivre', m-.6, m+1.1, (.40,.13,.06)); M['COEUR'] = lum('coeur bleu', (.35,.60,1), 7)
    S.sE(lambda x, z: NOMS[n](x+1.83, z))
