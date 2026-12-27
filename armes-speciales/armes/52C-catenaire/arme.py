# 52C Caténaire, v2 : modele complet de cette arme. Bouche +X, haut +Z, cote visible -Y.
# Lancer par rendre.ps1 (vues : hero,d1,d2,d3). La v1 est dans arme-v1.py.
# Point 1 (silhouette) : deux rails de metro traversent l'arme, canon court pris entre eux, pantographe reduit articule au bout des rails.
import sys, os, time, traceback; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'commun'))
from textures import *
from textures import _ecrit as E
VOLT = (.03,.25,1)

# ---- reperes de proportions
ARR, AV = 1.25, 4.0            # corps : arriere, avant
ZR = .42                       # hauteur de l'axe des rails
CROSSE = .34                   # bout arriere des rails
BRIDE, NEZ = 4.52, 5.0         # plaque du milieu, plaque de bouche
PIV = (5.06, .48)              # pivot des bras (x, z)
GEN = (5.52, .78)              # genou

def tige(a, b, r, mat, n=32, nom='tige'):
    a, b = Vector(a), Vector(b); L = (b-a).length
    o = tour([(0,r*.85),(r*.2,r),(L-r*.2,r),(L,r*.85)], mat, a, n=n, nom=nom); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (b-a).to_track_quat('X','Z'); return o
def rail_metro(x0, x1, z, s):
    """Vrai profil de rail : patin, ame, champignon. s = 1 champignon en haut, -1 en bas."""
    d = [(.115,-.09),(.115,-.066),(.028,-.044),(.028,.022),(.082,.038),(.082,.078),(.066,.09)]; q = d+[(-y,h) for y,h in reversed(d)]
    bm = bmesh.new(); A, B = ([bm.verts.new((x,y,z+s*h)) for y,h in q] for x in (x0,x1)); n = len(q)
    bm.faces.new(A); bm.faces.new(B[::-1]); [bm.faces.new((A[i],A[(i+1)%n],B[(i+1)%n],B[i])) for i in range(n)]
    return depuis_bm(bm, 'rail', M['ACIER'], .008, 2)

# ---- morceaux
def fil(a, b, mat, amp=.10, niv=5, r=.010, bouts=(1,.6), via=()):
    """Trait de foudre : cassures de plus en plus fines."""
    p = [Vector(a), *map(Vector, via), Vector(b)]
    for k in range(niv):
        q = [p[0]]
        for u, v in zip(p, p[1:]): q += [(u+v)/2+Vector([random.uniform(-1,1)*amp for _ in range(3)]), v]
        p = q; amp *= .52
    n = len(p)-1; o = cable(p, r, mat, [bouts[0]+(bouts[1]-bouts[0])*i/n for i in range(n+1)], 'foudre', res=1); o.data.bevel_resolution = 2
    for bp in o.data.splines[0].bezier_points: bp.handle_left_type = bp.handle_right_type = 'VECTOR'
    return p
def lampe(x, z0, z1, y=-.19, r=.115):
    """Ampoule de voiture de metro : culot, verre, filament."""
    tour([(z0,r*.95),(z0+.02,r*1.05),(z0+.06,r*1.05),(z0+.07,r*.8)], M['LAITON'], (x,y,0), 'Z', n=32); tour([(z1-.05,r*.6),(z1-.03,r*.75),(z1+.03,r*.75)], M['LAITON'], (x,y,0), 'Z', n=24)
    tour([(a,b) for a,b in courbe([(z0+.05,r*.75),(z0+.11,r*.98),((z0+z1)/2,r),(z1-.09,r*.92),(z1-.03,r*.55)],6)], M['VERRE'], (x,y,0), 'Z', nom='verre')
    cable([(x+.035*math.cos(k*pi/3),y+.035*math.sin(k*pi/3),z0+.08+(z1-z0-.14)*k/42) for k in range(43)], .009, M['FILAMENT'], nom='filament', res=3)

def chassis(arriere=CROSSE):
    rail_metro(arriere, NEZ, ZR, 1); rail_metro(AV-.1, NEZ, -ZR, -1)
    for x, e in ((BRIDE,.09),(NEZ,.13)):          # plaques qui tiennent rails et canon
        profil([(x-e/2,-.56),(x-e/2,.56),(x+e/2,.56),(x+e/2,-.56)], .56, M['NOIR'], 'bride', bev=.025)
        for z in (-.47,-.16,.16,.47): boulon(x, -.28, z, .024, L=.0)

def crosse():
    """Lattes de banquette de metro en eventail, serrees par une bride d'acier."""
    n = 5; za = lambda k: .315-k*.128; zb = lambda k: .315-k*.188; x = CROSSE
    for k in range(n):
        profil([(1.32,za(k)-.006),(1.32,za(k+1)+.006),(x,zb(k+1)+.008),(x,zb(k)-.008)], .33+.02*(k%2), M['BOIS'], 'latte', bev=.022)
        z = (zb(k)+zb(k+1))/2; vis(x+.12,-.17,z+.008,M['LAITON'],M['VIDE'],.026)
    profil([(x+.05,.56),(x-.03,.57),(x-.08,-.66),(x,-.67),(x+.05,-.58)], .40, M['ACIER'], 'plaque de couche', bev=.02); profil([(x-.03,.55),(x-.12,.50),(x-.15,.25),(x-.17,-.45),(x-.16,-.62),(x-.08,-.67)], .39, M['GOMME'], 'talon', bev=.04)
    profil([(1.00,.33),(1.09,.33),(1.04,-.45),(.95,-.47)], .39, M['ACIER'], 'bride de crosse', bev=.012); [boulon(1.03-.03*k,-.195,.18-k*.40,.026,L=.01) for k in (0,1)]
def corps(E_=True):
    a, b = ARR, AV; dv = 1.59 if E_ else 1.74
    # carcasse de fonte, ouverte au milieu sur les lampes
    profil([(a,0),(b,0),(b,-.50),(b-.10,-.58),(a+.37,-.58),(a,-.34)], .64, M['NOIR'], 'carter', bev=.035)
    profil([(3.62,-.02),(3.62,.55),(3.70,.63),(b-.03,.63),(b,.58),(b,-.02)], .64, M['NOIR'], 'bloc avant', bev=.035)
    # restes de voiture : cabine creme dechiree, tole sarcelle
    if E_: profil([(a,-.02),(a,.30),(a+.12,.46),(a+.36,.62),(1.785,.62),(1.80,.56),(1.86,.50),(1.875,.39),(1.95,.28),(1.97,.16),(2.04,.06),(2.07,-.02)], .72, M['CREME'], 'cabine', bev=.03)
    else: profil([(a,-.02),(a,.30),(a+.12,.46),(a+.42,.64),(2.60,.64),(2.58,.575),(2.30,.565),(2.21,.50),(2.17,.36),(2.18,.14),(2.12,-.02)], .72, M['CREME'], 'cabine', bev=.03)
    for s in (-1,1): profil([(a+.03,-.05)]+([(2.80,-.05),(2.865,-.12),(2.95,-.18),(2.985,-.215)] if E_ else [(3.10,-.05),(3.035,-.17),(3.00,-.185),(3.005,-.225)])+[(2.90,-.41),(2.872,-.415),(2.83,-.50),(a+.42,-.50),(a+.03,-.29)], .035, M['SARCELLE'], 'tole', y=s*.335, bev=.008)
    y = -.36; x = dv; boite((x,y+.004,.24),(.46,.03,.30),M['NOIR'],.03); boite((x,y-.003,.24),(.37,.03,.21),lum('vitre',(.35,.6,.8),.35),.015)
    for k in range(4): boite((x-.12+k*.08,y-.022,.24),(.014,.014,.26),M['ACIER'],.003)
    rivets((x-.2,.43),(x+.2,.43),5,y,.013,'LAITON'); rivets((x-.2,.05),(x+.2,.05),5,y,.013,'LAITON'); rivets((1.36,-.10),(2.70 if E_ else 2.88,-.10),9,-.352,.013,'ACIER'); rivets((1.76,-.455),(2.70,-.455),8,-.352,.013,'ACIER')
    E('M 4',(3.81,-.322,.34),.20,M['BLANC'],'impact.ttf'); y = -.355
    for k in range(7): boite((2.06+k*.10,y,-.29),(.05,.02,.17),M['VIDE'],.008,(0,.2,0)); boite((2.07+k*.10,y-.012,-.29),(.018,.026,.17),M['ACIER'],.006,(0,.2,0))
    interrupteur(1.72,y-.004,-.28); 
    if not E_: levier(3.42,-.325,-.20,.22)
    voyant(3.90 if E_ else 3.86,-.325,.13 if E_ else -.13,lum('rouge',(1,.03,.01),2),.03); plaque(3.16 if E_ else 3.56,-.42,.50,.15,-.325,['DIR. PORTE EST'],'PLAQUE',.055,'ENCRE')
    profil([(a+.42,-.54),(b-.05,-.54),(b-.13,-.70),(a+.50,-.70)], .38, M['NOIR'], 'dessous', bev=.025); pontet(2.44, -.68)

# ---- quatre coeurs d'energie au choix (ouverture x 2.18 a 3.62, z 0 a .33 sous le rail)
def tube_verre(p, r, mat='VERRE', nom='verre'): return cable(p, r, M[mat], nom=nom, res=10)
def coeur_A():
    """Quatre ampoules de voiture de metro, gardees par une main courante. (Wunderwaffe DG-2)"""
    boite((2.9,.05,.17), (1.5,.10,.36), M['ACIER'], .01, nom='fond des lampes')
    for k in range(4): lampe(2.40+k*.325, .0, .36)
    for z in (.10,.27): cable([(2.10,-.33,z),(2.22,-.345,z),(3.52,-.345,z),(3.66,-.33,z)], .015, M['LAITON'], nom='main courante')
    lueur((2.9,-.35,.18),3)
def coeur_B():
    """Redresseur a vapeur de mercure : poire de verre qui depasse du toit, tentacules allumees. (sous-stations de metro, KT-4)"""
    boite((2.9,.12,.15), (1.5,.10,.34), M['NOIR'], .01, nom='fond'); x, y = 2.90, -.13
    tour([(-.03,.24),(.02,.27),(.06,.27),(.08,.22)], M['LAITON'], (x,y,0), 'Z', nom='socle')
    tour(courbe([(.05,.10),(.10,.17),(.20,.20),(.34,.27),(.52,.335),(.72,.335),(.88,.24),(.97,.11),(1.0,.05)],7), M['VERRE'], (x,y,0), 'Z', nom='poire')
    tour([(.97,.06),(.99,.085),(1.05,.085),(1.07,.05)], M['LAITON'], (x,y,0), 'Z', nom='culot'); tour([(.07,.11),(.095,.12),(.10,.02)], M['VIF'], (x,y,0), 'Z', nom='mercure')
    tour(courbe([(.10,.05),(.16,.10),(.34,.17),(.52,.22),(.70,.21),(.84,.10)],6), M['PLASMA'], (x,y,0), 'Z', nom='plasma')
    tore(.352, .017, M['LAITON'], (x,y,.62), (0,pi/2,0)); [cable([(x+.36*math.cos(a),y+.36*math.sin(a),.62),(x+.37*math.cos(a),y+.37*math.sin(a),.35),(x+.28*math.cos(a),y+.28*math.sin(a),.04)], .014, M['LAITON'], nom='etrier') for a in (-2.45,-.70,.9,2.2)]
    for a, L, h in ((-2.98,.50,.31),(-.16,.50,.31),(-2.30,.36,.25),(-.84,.36,.25)):      # tentacules : partent du bas, remontent, finissent par une anode noire
        u = Vector((math.cos(a),math.sin(a)*.62,0)); O = Vector((x,y,.17)); Z = Vector((0,0,1)); P = [O+u*.12, O+u*.28-Z*.03, O+u*(L-.05)-Z*.03, O+u*L+Z*.05, O+u*L+Z*(h-.10)]
        tube_verre(P, .062); cable(P, .024, M['TENTACULE'], nom='tentacule'); q = P[-1]; tour([(-.04,.068),(-.02,.075),(.05,.075),(.07,.05),(.13,.045)], M['NOIR'], q, 'Z', n=28, nom='anode'); tour([(.12,.028),(.17,.028)], M['LAITON'], q, 'Z', n=6)
        cable([q+Z*.16, q+Z*.24+Vector((0,-.02,0)), q+Z*.17+Vector((0,.20,0))], .014, M['TRESSE'], nom='fil')
    for k in range(3): arc((x,y,.11),(x+random.uniform(-.15,.15),y-.08,.78),.08,.007,(1,.4),1,False)
    lueur((x,y-.30,.25),7,.15)
def dynamo(x, z, R, n, y=-.12):
    """Roue bobinee derriere un hublot de fonte, collecteur de cuivre au centre."""
    tour([(0,R+.05),(.22,R+.05),(.25,R+.03),(.25,R-.03),(.20,R-.05),(.02,R-.05)], M['NOIR'], (x,y,z), 'Y', ferme=True, n=72, nom='couronne'); tour([(.03,R-.04),(.05,R-.04)], M['LUEUR'], (x,y,z), 'Y', nom='fond lumineux')
    for k in range(10 if R > .22 else 7): a = 2*pi*k/(10 if R > .22 else 7)+.2; tour([(0,.020),(.02,.020),(.028,.014)], M['VIF'], (x+R*math.cos(a),y-.25,z+R*math.sin(a)), 'Y', n=6, nom='ecrou')
    e = min(1, R/.28)
    for k in range(n):
        a = 2*pi*k/n+.3; d = Vector((math.cos(a),0,math.sin(a))); c = Vector((x,y-.13,z)); oriente(tour([(.05,.030*e),(R-.06,.030*e)], M['ACIER'], c, n=16, nom='bras'), d); oriente(ondule(R*.40, R-.075, .040*e, .024*e, 5, 'CUIVRE', c, seg=24), d)
    tour([(0,R*.36),(.19,R*.36),(.21,R*.32)], M['CUIVRE'], (x,y-.04,z), 'Y', nom='collecteur'); [boite((x+R*.345*math.cos(2*pi*k/18),y-.245,z+R*.345*math.sin(2*pi*k/18)), (.05*e,.02,.007), M['VIDE'], 0, (0,-2*pi*k/18,0)) for k in range(18)]
    tour([(0,.050*e),(.25,.050*e),(.27,.036*e)], M['LAITON'], (x,y-.02,z), 'Y', n=6, nom='moyeu'); [lueur((x+R*.62*math.cos(q),y-.12,z+R*.62*math.sin(q)),1.3*e*e,.03) for q in (.9,3.0,5.1)]
def cartouche(P, d, r=.098, mort=False, L=1.):
    """Gros fusible de verre a anneau, charge de foudre ; mort = grille."""
    at = lambda o: oriente(o, d); q = P+d*(.90*L)
    at(tour([(-.02,r*1.12),(.0,r*1.18),(.10,r*1.18),(.12,r)], M['LAITON'], P, n=36, nom='culot')); at(tour([(.10,r*.95),(.66*L,r*.95)], M['VERRE_NOIR' if mort else 'VERRE'], P, n=36, nom='cartouche')); at(tour([(.64*L,r),(.66*L,r*1.16),(.77*L,r*1.16),(.79*L,r),(.80*L,r*.5),(.86*L,r*.45)], M['LAITON'], P, n=36, nom='tete'))
    cable([q+Vector((-.055,0,-.01)),q+Vector((-.045,0,.05)),q+Vector((.045,0,.05)),q+Vector((.055,0,-.01))], .013, M['ACIER'], nom='poignee', cyc=True); [at(tore(r*.99, .010, M['ACIER'], P+d*s*L)) for s in (.24,.52)]
    if not mort: [arc(P+d*.12+Vector((0,-.02,0)), P+d*(.64*L)+Vector((0,-.02,0)), .050, .012 if z == 0 else .006, (1,1), 1, z == 0) for z in range(2)]; lueur(P+d*.38+Vector((0,-.18,0)),1.5,.05)
def coeur_C():
    """Deux dynamos a nu. (GKZ-45, D.I.E.)"""
    boite((2.9,.05,.17), (1.5,.10,.36), M['NOIR'], .01, nom='fond'); dynamo(2.51,.23,.27,5); dynamo(3.13,.23,.33,6)
    arc((2.66,-.38,.44), (2.94,-.38,.51), .05, .010, (1,1), 2); arc((2.60,-.36,.25),(3.02,-.36,.20),.05,.008,(1,1),2); lueur((2.87,-.45,.4),3)
def coeur_D():
    """Ratelier de cartouches inclinees. (KT-4, Thundergun)"""
    boite((2.9,.05,.17), (1.5,.10,.36), M['NOIR'], .01, nom='fond'); d = Vector((.46,0,.888))
    for k in range(4): cartouche(Vector((2.40+.262*k,-.235,-.02)), d, mort=k == 3)
    for z in (.10,.36): boite((2.93+(z-.1)*.5,-.345,z), (1.20,.022,.060), M['ACIER'], .008, nom='bride'); [boulon(2.40+.262*k+.131+z*.52,-.356,z,.017,L=.0) for k in range(4)]
def coeur_E():
    """C + D : trois cartouches couchees vers la cabine alimentent une grosse dynamo, qui entraine une moyenne en diagonale."""
    boite((2.9,.05,.17), (1.5,.10,.36), M['NOIR'], .01, nom='fond'); d = Vector((-.46,0,.888)); b = lambda k: 2.215+.208*k
    for k in range(3): cartouche(Vector((b(k),-.235,-.01)), d, .086, k == 0)
    for z in (.10,.38): boite((b(1)-z*.52,-.332,z), (.66,.022,.055), M['ACIER'], .008, nom='bride'); [boulon(b(k)+.104-z*.52,-.343,z,.016,L=.0) for k in range(-1,3)]
    dynamo(3.165,.20,.42,7,-.14); dynamo(3.765,-.285,.245,5,-.20)
    arc((3.40,-.42,.03),(3.63,-.46,-.17),.05,.011,(1,1),2); arc((3.20,-.41,.20),(2.95,-.41,.47),.05,.006,(1,.6),1,False); arc((3.12,-.41,.18),(3.02,-.41,-.10),.05,.005,(1,.6),0,False); lueur((3.5,-.55,-.05),2.5)
# ---- quatre crosses au choix, chacune avec sa poignee
def profil_troue(ext, trous, larg, mat, nom, bev=.05):
    """Contour (x,z) lisse avec des ouvertures, bords arrondis."""
    cu = bpy.data.curves.new(nom,'CURVE'); cu.dimensions = '2D'; cu.fill_mode = 'BOTH'; cu.extrude = larg/2-bev; cu.bevel_depth = bev; cu.bevel_resolution = 5; cu.offset = -bev
    for c in [ext]+trous:
        q = lisse(c, 8); s = cu.splines.new('POLY'); s.points.add(len(q)-1); s.use_cyclic_u = True
        for p, (x,z) in zip(s.points, q): p.co = (x,z,0,1)
    o = bpy.data.objects.new(nom, cu); o.rotation_euler = (pi/2,0,0); bpy.context.scene.collection.objects.link(o); cu.materials.append(M[mat]); return o
def poignee_en(mat): v = M['GRIP']; M['GRIP'] = M[mat]; poignee(1.98,-.68); M['GRIP'] = v
def crosse_A():
    """Lattes de banquette, poignee assortie."""
    crosse(); poignee_en('BOIS')
def crosse_B():
    """Fusil de sniper : un seul bloc de noyer evide, poignee comprise. (Wunderwaffe Scharfschutze)"""
    x = CROSSE
    profil_troue([(1.34,.31),(.90,.30),(x+.02,.31),(x-.02,-.10),(x+.02,-.72),(.52,-.84),(1.00,-.93),(1.42,-1.26),(1.72,-1.50),(1.98,-1.50),(2.08,-1.34),(2.14,-1.02),(2.26,-.80),(2.46,-.62),(2.10,-.55),(1.62,-.50),(1.36,-.30)], [[(1.10,-.24),(.80,-.20),(.66,-.36),(.78,-.62),(1.16,-.74),(1.48,-1.02),(1.68,-1.05),(1.74,-.84),(1.58,-.62),(1.32,-.44)]], .40, 'BOIS', 'crosse evidee', .07)
    profil([(x+.05,.56),(x-.03,.57),(x-.08,-.72),(x+.06,-.80)], .42, M['LAITON'], 'plaque de couche', bev=.02); profil([(x-.03,.55),(x-.12,.50),(x-.15,.25),(x-.17,-.50),(x-.16,-.68),(x-.08,-.73)], .41, M['GOMME'], 'talon', bev=.04)
    tour([(0,.13),(.012,.13),(.02,.115)], M['LAITON'], (.56,-.20,.06), 'Y', nom='medaillon'); E('750 V',(.56,-.224,.06),.075,M['VIDE']); [vis(a,-.20,b,M['LAITON'],M['VIDE'],.03) for a,b in ((1.20,-.02),(1.98,-.72),(1.86,-1.36),(.50,-.60))]
def crosse_C():
    """Tampon de wagon : disque d'acier sur gros ressort, il encaisse le recul. Poignee gainee de cuir. (Thundergun)"""
    tour([(1.32,.33),(1.20,.33),(1.17,.31),(1.14,.24),(.92,.20),(.90,.17),(1.30,.17)], M['NOIR'], ferme=True, n=64, nom='boisseau')
    for k in range(8): t = 2*pi*k/8+.2; tour([(0,.030),(-.035,.030),(-.045,.022)], M['VIF'], (1.17,.285*math.cos(t),.285*math.sin(t)), n=6, nom='ecrou')
    tour([(.46,.11),(1.2,.11)], M['VIF'], nom='tige'); ressort((.52,0,0),(.93,0,0),.185,.036,4)
    tour([(.52,.16),(.50,.24),(.46,.30),(.44,.45),(.42,.475),(.37,.475),(.34,.45),(.315,.25),(.305,.02)], M['ACIER'], n=96, nom='disque'); tour([(.36,.480),(.43,.480)], M['DANGER'], nom='bande'); poignee_en('BOIS')
    for k in range(9):                      # laniere enroulee
        z = -.90-k*.063; q = 2.19-k*.026; cable([(q-.20,-.13,z+.03),(q-.10,-.212,z+.012),(q+.10,-.212,z-.025),(q+.19,-.13,z-.045),(q+.19,.13,z-.045),(q-.20,.13,z+.03)], .036, M['CUIR'], nom='laniere', cyc=True)
def crosse_D():
    """Barres de maintien : tubes de laiton cintres, epauliere de cuir, le tube rejoint la poignee. (KT-4)"""
    for y in (-.11,.11): cable([(1.30,y,.16),(.90,y,.19),(.52,y,.18),(.36,y,.02),(.34,y,-.35),(.42,y,-.68),(.66,y,-.80),(1.05,y,-.86),(1.45,y,-1.18),(1.78,y*.8,-1.42),(1.96,y*.6,-1.44)], .046, M['LAITON'], nom='barre')
    for x, z, a in ((1.22,.165,0),(.62,.19,0),(.78,-.815,.12),(1.40,-1.14,.66)):
        for y in (-.11,.11): oriente(tour([(-.05,.060),(-.04,.068),(.04,.068),(.05,.060)], M['VIF'], (x,y,z), n=28, nom='raccord'), (math.cos(a),0,-math.sin(a)))
        oriente(tour([(-.11,.035),(.11,.035)], M['VIF'], (x,0,z), n=20, nom='traverse'), (0,1,0))
    profil(lisse([(.44,.10),(.30,.14),(.22,.0),(.20,-.32),(.26,-.64),(.40,-.72),(.45,-.55),(.42,-.30),(.43,-.05)],6), .40, M['CUIR'], 'epauliere', bev=.07, seg=6)
    for k in range(9): boite((.232+.004*abs(k-4),0,.02-k*.075), (.03,.30,.012), M['LAITON'], .004, nom='couture')
    v = M['GRIP']; poignee_en('BAKE')
# ---- quatre chargeurs au choix, avec la prise de la main gauche
def poignee_avant(x=BRIDE, z=-.56):
    """Poignee de bois tournee, vissee sous la bride."""
    tour([(z-.76,.05),(z-.74,.095),(z-.69,.108),(z-.66,.09)], M['LAITON'], (x,0,0), 'Z', nom='pommeau'); tour(courbe([(z-.67,.088),(z-.60,.104),(z-.40,.112),(z-.20,.094),(z-.11,.086),(z-.07,.105)],6), M['BOIS'], (x,0,0), 'Z', nom='poignee avant'); tour([(z-.08,.10),(z-.06,.12),(z,.12),(z+.02,.10)], M['ACIER'], (x,0,0), 'Z', nom='collet')
def cosse(p, d, r=.05): oriente(tour([(-.02,r*1.5),(.05,r*1.5),(.07,r*1.15),(.12,r*1.1)], M['LAITON'], p, n=6, nom='cosse'), d)
def chargeur_B():
    """Touret : le cable haute tension s'enroule dans un tambour de fonte. (chargeurs a tambour, Thundergun)"""
    x, z = 3.60, -1.10; profil([(3.24,-.60),(3.98,-.60),(3.90,-.80),(3.32,-.80)], .40, M['NOIR'], 'puits', bev=.03)
    tour([(-.17,.12),(.17,.12)], M['NOIR'], (x,0,z), 'Y', nom='fut'); [tore(.20+.066*q, .034, M['TRESSE'], (x,-.135+.054*k*1.25,z), (0,0,pi/2), 'cable enroule') for q in range(3) for k in range(5)]
    for s in (-1,1):
        tour([(-.022,.44),(-.018,.455),(.018,.455),(.022,.44),(.022,.385),(-.022,.385)], M['NOIR'], (x,s*.20,z), 'Y', ferme=True, n=72, nom='jante'); tour([(-.022,.13),(.03,.13),(.035,.11)], M['NOIR'], (x,s*.20,z), 'Y', nom='moyeu')
        for k in range(5): a = 2*pi*k/5+.35; boite((x+.255*math.cos(a),s*.20,z+.255*math.sin(a)), (.28,.036,.075), M['NOIR'], .010, (0,-a,0), 'rayon')
    for k in range(10): a = 2*pi*k/10; tour([(0,.017),(.018,.017),(.024,.012)], M['VIF'], (x+.42*math.cos(a),-.22,z+.42*math.sin(a)), 'Y', n=6, nom='ecrou')
    tour([(0,.075),(.03,.075),(.05,.05)], M['LAITON'], (x,-.23,z), 'Y', n=6, nom='ecrou'); plaque(x,-.70,.34,.12,-.205,['750 V'],'DANGER' if False else 'SARCELLE',.07,'BLANC')
    cable([(x+.33,-.04,z-.02),(x+.47,-.05,z+.20),(x+.56,-.06,z+.42),(4.24,-.06,-.56)], .034, M['TRESSE'], nom='cable'); cosse((4.24,-.06,-.50),(-.1,0,-1),.040); poignee_avant()
def chargeur_C():
    """Bacs d'accumulateurs en verre : plaques de plomb dans l'acide qui luit. (Wunderwaffe, GKZ-45)"""
    boite((3.60,0,-.65), (.88,.44,.12), M['NOIR'], .025, nom='couvercle'); boite((3.60,0,-1.40), (.92,.48,.09), M['NOIR'], .025, nom='plateau')
    for x in (3.385,3.815):
        boite((x,0,-1.03), (.37,.38,.64), M['VERRE'], .05, nom='bac'); boite((x,.03,-1.09), (.31,.26,.48), M['ACIDE'], .02, nom='acide')
        for k in range(4): boite((x-.105+k*.07,-.125,-1.05), (.022,.07,.50), M['NOIR' if k%2 else 'ACIER'], .004, nom='plaque de plomb')
        for s in (-1,1): isol(-.75,-.69,.06,1,(x+s*.09,-.12,0),'Z')
        lueur((x,-.10,-1.20),1.6,.16)
    for x in (3.175,3.60,4.025): boite((x,-.215,-1.02), (.045,.03,.72), M['ACIER'], .006, nom='corniere'); boulon(x,-.23,-.67,.016,L=0); boulon(x,-.23,-1.38,.016,L=0)
    boite((3.60,-.235,-.80), (.50,.020,.045), M['CUIVRE'], .006, nom='barre'); [boulon(3.60+s*.20,-.245,-.80,.022,L=.01) for s in (-1,1)]; boite((3.60,-.243,-1.40), (.60,.012,.07), M['DANGER'], .002)
    cable([(4.02,-.16,-.70),(4.16,-.16,-.78),(4.28,-.12,-.70),(4.28,-.08,-.54)], .034, M['TRESSE'], nom='cable'); cosse((4.28,-.08,-.50),(0,0,-1),.040); cosse((4.02,-.16,-.70),(1,0,-.3),.036); poignee_avant()
def chargeur_D():
    """Transformateur a ailettes sous le canon, il sert de garde-main ; petit accumulateur devant la detente. (Wunderwaffe DG-2)"""
    profil([(4.06,-.55),(4.94,-.55),(4.98,-.64),(4.94,-.98),(4.82,-1.08),(4.18,-1.08),(4.06,-.98)], .40, M['NOIR'], 'cuve', bev=.03)
    for k in range(9): boite((4.17+k*.083,0,-.80), (.024,.60,.40), M['NOIR'], .008, nom='ailette')
    for z in (-.62,-.98): boite((4.50,-.302,z), (.80,.018,.035), M['ACIER'], .005, nom='lisse')
    for x in (4.13,4.87): tour([(-.225,.03),(-.24,.03)], M['VIF'], (x,0,-.62), 'Y', n=6)
    profil([(3.26,-.64),(3.84,-.64),(3.93,-1.24),(3.86,-1.32),(3.42,-1.36),(3.35,-1.30)], .42, M['NOIR'], 'accumulateur', bev=.045); E('72 V',(3.57,-.218,-.76),.09,M['BLANC']); boite((3.645,-.216,-1.24),(.46,.012,.07),M['DANGER'],.002,(0,-.08,0))
    for k in range(6): o = boite((3.585+k*.012,0,-.86-k*.055), (.56,.47,.020), M['NOIR'], .006, nom='nervure')
    for k, z in enumerate((-.78,-.92)): isol(-.10,.06,.062,2,(4.02,-.10-.0*k,z)); cable([(3.86,-.10,z-.02),(3.94,-.10,z),(4.07,-.10,z)], .022, M['CUIVRE'], nom='barre')
    for x in (4.30,4.70): cable([(x,-.31,-.60),(x,-.325,-.80),(x,-.31,-1.00),(x,-.18,-1.10),(x,.18,-1.10),(x,.31,-1.00),(x,.325,-.80),(x,.31,-.60)], .024, M['CUIR'], nom='sangle')
def chargeur_A():
    # batterie en chargeur, devant la detente
    profil([(3.20,-.66),(3.94,-.66),(4.06,-1.30),(3.98,-1.40),(3.38,-1.46),(3.30,-1.38)], .46, M['NOIR'], 'batterie', bev=.05)
    for k in range(4): boite((3.44+k*.13,-.235,-1.02), (.04,.02,.40), M['VIDE'], .006, (0,-.13,0), 'fente')
    E('72 V',(3.60,-.238,-.75),.10,M['BLANC']); boite((3.68,-.236,-1.32),(.58,.012,.08),M['DANGER'],.002,(0,-.08,0))
    tuyau([(4.02,-.08,-1.12),(4.26,-.10,-1.12),(4.50,-.10,-.92),(BRIDE,-.10,-.60)], .045, 'BRIQUE')

# ---- quatre canons au choix, sobres : la bouche reste la vedette
def canon_B():
    """Manchon ajoure : barreaux de fonte autour d'un tube qui luit a peine. (Wunderwaffe DG-2)"""
    g = G('tube luisant'); lu = g.m; g.p.inputs['Base Color'].default_value = (.010,.014,.022,1); g.p.inputs['Roughness'].default_value = .3; g.p.inputs['Emission Color'].default_value = (.02,.20,1,1)
    g.l(g.rampe(g.op('ADD', g.op('MULTIPLY', g.rampe(g.bruit(5,6,.65), .40, .68), .85), .06), 0, 1, 0, .75), g.p.inputs['Emission Strength'])          # lueur irreguliere, comme un gaz
    for a, b in ((AV+.01,BRIDE-.045),(BRIDE+.045,NEZ-.065)):
        tour([(a,.205),(b,.205)], lu, nom='tube'); n = 14
        for x0, x1 in ((a,a+.075),(b-.075,b)): tour([(x0,.21),(x0,.315),(x0+.012,.327),(x1-.012,.327),(x1,.315),(x1,.21)], M['NOIR'], n=72, nom='bague')
        for k in range(n): t = 2*pi*(k+.5)/n; o = boite(((a+b)/2,.283*math.cos(t),.283*math.sin(t)), (b-a-.10,.062,.050), M['NOIR'], .012, nom='barreau'); o.rotation_euler = (t-pi/2,0,0)
        for k in range(8): t = 2*pi*k/8+.2; oriente(tour([(-.01,.018),(.008,.016),(.013,.006)], M['LAITON'], (a+.037,.327*math.cos(t),.327*math.sin(t)), n=12, nom='vis'), (0,math.cos(t),math.sin(t)))
def canon_C():
    """Tube a decharge : un cylindre de verre, deux electrodes, un seul trait de foudre. (cylindre du Ray Gun Mark II)"""
    a, b = AV+.01, NEZ-.065
    for x0, x1 in ((a,BRIDE-.045),(BRIDE+.045,b)):
        tour([(x0+.05,.27),(x1-.05,.27)], M['VERRE'], n=72, nom='verre')
        for x in (x0+.04,x1-.04): tour([(x-.04,.20),(x-.04,.285),(x-.028,.300),(x+.028,.300),(x+.04,.285),(x+.04,.20)], M['LAITON'], n=72, nom='collier')
        for k in range(3): t = 2*pi*k/3+.55; cable([(x0+.04,.312*math.cos(t),.312*math.sin(t)),(x1-.04,.312*math.cos(t),.312*math.sin(t))], .014, M['ACIER'], nom='tirant')
    tour([(a,.24),(a+.09,.24),(a+.12,.15),(a+.17,.05),(a+.24,.012)], M['CUIVRE'], nom='electrode'); tour([(b,.24),(b-.09,.24),(b-.12,.15),(b-.15,.05),(b-.20,.012)], M['CUIVRE'], nom='electrode')
    tour([(BRIDE-.10,.045),(BRIDE+.10,.045)], M['CUIVRE'], nom='passage'); fil((a+.24,0,0),(BRIDE-.09,0,0),M['ARC'],.07,4,.013,(1,1)); fil((a+.20,0,.03),(BRIDE-.09,0,.02),M['FILET'],.10,4,.005,(1,1)); fil((BRIDE+.09,0,0),(b-.20,0,0),M['ARC'],.05,4,.013,(1,1)); lueur((4.30,-.70,.05),1.6,.1)
def canon_D():
    """Fut etage : trois marches de fonte noire, trois joncs de laiton, rien d'autre. (canon de la Scharfschutze)"""
    a, b, c, d = AV+.01, BRIDE-.045, BRIDE+.045, NEZ-.065
    tour([(a,.32),(a+.16,.32),(a+.175,.305),(a+.175,.275),(a+.33,.275),(a+.345,.26),(a+.345,.235),(b,.235)], M['NOIR'], n=72, nom='fut'); tour([(c,.235),(c+.11,.235),(c+.15,.20),(d,.20)], M['NOIR'], n=72, nom='fut')
    for x, r in ((a+.178,.292),(a+.348,.250),(c+.15,.212)): tore(r, .017, M['LAITON'], (x,0,0), nom='jonc')
    for k in range(4): x = c+.215+k*.042; tour([(x,.20),(x,.265),(x+.016,.265),(x+.016,.20)], M['ACIER'], n=72, nom='ailette')
def canon_A():
    # canon court et gros : le bobinage entoure le tube, puis la porcelaine
    ondule(AV+.02, BRIDE-.05, .27, .055, 7, 'CUIVRE'); [tour([(0,.34),(.03,.36),(.06,.34)], M['NOIR'], (x,0,0)) for x in (AV-.01,BRIDE-.10)]
    isol(BRIDE+.05, NEZ-.06, .33, 3)

# ---- foudre et lueur
def halo(p, r, mat):
    cable(p, r, mat, [.5]+[1]*(len(p)-2)+[.4], 'halo', res=4)
def arc(a, b, amp=.08, r=.016, bouts=(.7,.7), filets=2, gros=True, via=()):
    """Arc principal : coeur blanc, gaine bleue, petits filets."""
    a, b = Vector(a), Vector(b); p = fil(a, b, M['ARC'] if gros else M['FILET'], amp, 4 if via else 5, r, bouts, via); L = (b-a).length
    if gros: cable(p, r*2.3, M['GAINE'], [bouts[0]+(bouts[1]-bouts[0])*i/(len(p)-1) for i in range(len(p))], 'gaine', res=1)
    for _ in range(filets):
        q = random.choice(p[4:-4]); fil(q, q+Vector((random.uniform(-.05,.30),random.uniform(-.18,.1),random.uniform(-.20,.20)))*min(1,L), M['FILET'], .05, 4, .0045, (1,.2))
    return p
def lueur(q, f, r=.10):
    l = bpy.data.lights.new('lueur','POINT'); l.color = (.30,.55,1); l.energy = f; l.shadow_soft_size = r; o = bpy.data.objects.new('lueur', l); o.location = Vector(q); bpy.context.scene.collection.objects.link(o)
def isol(x0, x1, R, n, pos=(0,0,0), axe='X'):
    """Isolateur en porcelaine bien rond : jupes a bord fin."""
    L = (x1-x0)/n; q = []
    for i in range(n):
        for u, h in ((0,.60),(.10,.62),(.20,.72),(.30,.88),(.38,.96),(.46,1.),(.54,1.),(.62,.96),(.70,.86),(.80,.72),(.90,.63)): q.append((x0+(i+u)*L, R*h))
    o = tour(q+[(x1,R*.60)], M['CERAM'], pos, axe, 72, 'isolateur')
    o.data.set_sharp_from_angle(angle=pi); return o
def oriente(o, d): o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(d).normalized().to_track_quat('X','Z'); return o
def electrode(L=.36):
    tour([(NEZ,.24),(NEZ+.10,.26),(NEZ+.16,.20)], M['ACIER']); isol(NEZ+.14, NEZ+.32, .17, 2)
    tour([(NEZ+.30,.075),(NEZ+.36,.075),(NEZ+.30+L*.75,.024),(NEZ+.30+L,.004)], M['CUIVRE'], nom='electrode'); return Vector((NEZ+.30+L,0,0))

# ---- quatre bouches au choix
def bouche_A():
    """Griffes de pantographe : deux bras articules a ressorts, quatre griffes de cuivre. (Baton de Foudre, vrai pantographe)"""
    e = electrode(); Y = Vector((0,1,0)); T = []
    for s in (1,-1):
        P, Gn = Vector((PIV[0],0,s*PIV[1])), Vector((5.50,0,s*.80))
        for y in (-.25,.25): boite((NEZ+.05,y,P.z), (.24,.05,.20), M['ACIER'], .02, nom='chape')
        for y in (-.17,.17):
            tige(P+Y*y, Gn+Y*y, .055, M['BRIQUE'])
            cable([Gn+Y*y+Vector(q) for q in ((0,0,0),(.26,0,s*.10),(.66,0,s*.02),(1.00,0,-s*.24),(1.12,0,-s*.50))], .062, M['CUIVRE'], [1,1,.85,.55,.05], 'griffe')
            oriente(isol(-.12, .12, .115, 3, Gn+Y*y+Vector((.42,0,s*.088))), (1,0,-s*.12)); T.append(Gn+Y*y+Vector((1.12,0,-s*.50)))
        for q, l, r in ((P,.30,.06),(Gn,.25,.080)): tour([(-l,r),(l,r)], M['VIF'], q, 'Y'); boulon(q.x,-l,q.z,r*.62)
        ressort((P.x+.07,-.28,P.z+s*.06),(Gn.x-.07,-.28,Gn.z-s*.06),.055,.013,12)
        tour([(-.20,.030),(-.19,.040),(.19,.040),(.20,.030)], M['CUIVRE'], (Gn.x+.86,0,Gn.z-s*.115), 'Y', nom='barrette')
    c = Vector((6.32,-.10,0)); arc(T[0],c,.07,.016,(.5,1.2)); arc(c,T[2],.07,.016,(1.2,.5)); arc(e,c,.07,.013,(.5,1.1)); arc(T[1],T[3],.09,.007,(1,1),2,False)
    for s in (1,-1): arc(e,(6.0,0,s*.80),.09,.006,(1,.6),1,False)
    lueur(c+Vector((0,-.05,0)),28)
def bouche_B():
    """Couronne d'antennes : six tiges cintrees autour d'un canon de cuivre. (Wunderwaffe DG-2, Paralyzer)"""
    tour([(NEZ,.36),(NEZ+.05,.40),(NEZ+.16,.40),(NEZ+.20,.34)], M['NOIR'], nom='couronne'); isol(NEZ+.18, NEZ+.52, .21, 3)
    tour([(NEZ+.5,.13),(NEZ+.56,.13),(NEZ+.58,.085),(5.98,.075),(6.00,.10),(6.05,.10),(6.08,.05),(6.24,.006)], M['CUIVRE'], nom='electrode'); [tore(.105,.018,M['LAITON'],(5.66+.08*k,0,0)) for k in range(4)]
    e = Vector((6.24,0,0)); T = []
    for k in range(6):
        t = 2*pi*k/6+pi/2; u = Vector((0,math.cos(t),math.sin(t))); X = Vector((1,0,0)); lg = k%2 == 0; g = 1.0 if lg else .80
        oriente(isol(-.02, .20, .095, 2, X*(NEZ+.14)+u*.33), X*.8+u*.6)
        P = [X*a+u*b for a, b in ((NEZ+.30,.44),(NEZ+.30+.22*g,.66),(NEZ+.30+.62*g,.80),(NEZ+.30+1.02*g,.72),(NEZ+.30+1.30*g,.46),(NEZ+.30+1.34*g,.30))]
        cable(P, .036, M['ACIER'], [1.3,1.15,1,.95,.8,.6], 'antenne'); ligature_o(P[2], X, .036); T.append(P[-1])
        oriente(tour([(-.03,.045),(.02,.050),(.16,.004)], M['CUIVRE'], P[-1], n=20, nom='bec'), P[-1]-P[-2]); T[-1] = P[-1]+(P[-1]-P[-2]).normalized()*.15
    tore(.79, .014, M['LAITON'], (NEZ+.86,0,0)); tore(.62, .014, M['LAITON'], (NEZ+.48,0,0))
    for k in range(6): arc(e, T[k], .06, .013 if k%2 == 0 else .006, (1.1,.5), 1, k%2 == 0)
    [arc((6.50,0,0), q, .10, .010, (1.2,.15), 3) for q in ((7.05,-.1,.22),(7.0,-.15,-.28))]; arc(e,(6.5,0,0),.03,.014,(1,1),0); arc(T[4],T[5],.06,.006,(1,1),1,False); arc(T[2],T[3],.06,.006,(1,1),1,False); lueur((6.45,-.15,0),26)
def ligature_o(p, d, r):
    for k in range(4): oriente(tore(r+.008, .009, M['LAITON'], p+Vector(d)*(k*.018-.03)), d)
def bouche_C():
    """Moteur eventre : gros stator de moteur de metro, bobines de cuivre a nu, arc au centre. (Thundergun, D.I.E.)"""
    x0, x1 = NEZ+.04, NEZ+.86
    tour([(x0,.40),(x0+.02,.52),(x0+.14,.74),(x0+.18,.78),(x1-.16,.78),(x1-.14,.84),(x1,.84),(x1+.02,.80),(x1+.02,.60),(x1-.05,.56),(x0+.12,.50),(x0+.06,.40)], M['NOIR'], ferme=True, n=72, nom='stator')
    for k in range(20): t = 2*pi*k/20; o = boite(((x0+x1)/2+.01,.80*math.cos(t),.80*math.sin(t)), (.44,.10,.035), M['NOIR'], .008, nom='nervure'); o.rotation_euler = (t,0,0)
    for k in range(12): t = 2*pi*k/12+.13; tour([(0,.032),(.035,.032),(.045,.024)], M['VIF'], (x1+.015,.70*math.cos(t),.70*math.sin(t)), n=6, nom='ecrou')
    tour([(x1-.13,.846),(x1-.03,.846)], M['DANGER'], nom='bande')
    n = 8; T = []
    for k in range(n):                      # poles : noyau d'acier, bobine de cuivre autour, corne polaire
        t = 2*pi*k/n+pi/8; R = Matrix.Rotation(t-pi/2,4,'X'); X = x1+.02
        def pose(o, x, r): o.matrix_world = Matrix.Translation((x,0,0)) @ R @ Matrix.Translation((0,0,r)); return o
        for q in range(5): pose(cable([(-.24,-.10,0),(-.20,-.13,0),(.20,-.13,0),(.24,-.10,0),(.24,.10,0),(.20,.13,0),(-.20,.13,0),(-.24,.10,0)], .024, M['CUIVRE'], nom='spire', cyc=True, res=3), X-.02, .40+q*.043)
        pose(boite((0,0,0), (.40,.17,.30), M['ACIER'], .01, nom='noyau'), X-.02, .47); pose(boite((0,0,0), (.50,.24,.045), M['ACIER'], .012, nom='corne polaire'), X-.02, .345); T.append(Vector((X+.20,.33*math.cos(t),.33*math.sin(t))))
    tour([(NEZ,.20),(x0+.50,.20),(x0+.52,.16)], M['NOIR'], nom='arbre'); isol(x0+.50, x0+.74, .17, 2); tour([(x0+.72,.07),(x0+.86,.07),(x0+1.16,.004)], M['CUIVRE'], nom='electrode'); e = Vector((x0+1.16,0,0))
    for k in range(n): arc(e, T[k], .06, .013 if k%3 == 0 else .006, (1.1,.6), 1, k%3 == 0)
    for a, b in ((0,2),(3,5),(5,7)): p = arc(T[a], T[b]+Vector((.05,0,0)), .10, .006, (1,1), 1, False)
    for q in (Vector((.62,-.10,.30)),Vector((.70,-.2,-.05)),Vector((.55,.1,-.35))): arc(e, e+q, .10, .012, (1.1,.15), 3)
    lueur((x1+.10,0,0),30,.2)
def bouche_D():
    """Fourche a rails : les deux rails s'ecartent et finissent en pointe, l'arc grimpe entre deux semelles de cuivre. (Voltstorm, echelle de Jacob, 3e rail)"""
    d = [(.115,-.09),(.115,-.066),(.028,-.044),(.028,.022),(.082,.038),(.082,.078),(.066,.09)]; q = d+[(-y,h) for y,h in reversed(d)]; n = len(q)
    e = electrode(.26); St = lambda u: .30+.03*u+.17*u*u
    for s in (1,-1):
        bm = bmesh.new(); A = []
        for x, z, k, h in ((NEZ-.05,.42,1,1),(5.30,.425,1,1),(5.6,.47,1,1),(5.9,.55,1,1),(6.2,.66,1,1),(6.38,.735,1,1),(6.62,.80,.75,.55),(6.92,.86,.25,.10)): A.append([bm.verts.new((x+(.10*(-v/.09) if x > 6.3 else 0), y*k, s*(z+v*h))) for y, v in q])
        bm.faces.new(A[0]); bm.faces.new(A[-1][::-1]); [bm.faces.new((a[i],a[(i+1)%n],b[(i+1)%n],b[i])) for a, b in zip(A,A[1:]) for i in range(n)]
        depuis_bm(bm, 'rail fourche', M['ACIER'], .006, 2)
        P = [(5.36+.15*k,0,s*St(k/6)) for k in range(7)]                       # semelle frottante
        for y in (-.055,0,.055): cable([(a,y,z) for a,_,z in P]+[(6.42,y,s*.57)], .038, M['CUIVRE'], [1]*7+[.3], 'semelle')
        for x, z0, z1 in ((5.52,.30,.39),(5.98,.375,.515)): isol(-.05, .05+z1-z0, .085, 2, (x,0,s*z0), 'Z').rotation_euler = (0,-s*pi/2,0); boulon(x+.02,-.03,s*(z1+.055),.030,L=.02)
        boite((5.18,0,s*.42), (.10,.30,.25), M['NOIR'], .02, nom='frette'); boulon(5.18,-.15,s*.42,.03,L=.01)
        for x in (5.72,6.16): boite((x,-.03,s*(St((x-5.36)/.9)+.03)), (.07,.13,.05), M['LAITON'], .008, nom='bride de semelle')
    for x, amp, r, g in ((5.62,.03,.006,0),(5.86,.05,.010,1),(6.12,.07,.014,1),(6.36,.09,.018,1)):
        z = St((min(x,6.26)-5.36)/.9)-.03; b = .08+.42*(x-5.5)
        arc((x,-.03,z),(x,-.03,-z),amp,r,(.8,.8),2,bool(g),[(x+b*.62,-.05,z*.62),(x+b,-.06,z*.12),(x+b*.75,-.05,-z*.5)])
    arc(e,(5.55,0,.28),.04,.005,(1,1),0,False); arc(e,(5.60,0,-.28),.04,.005,(1,1),0,False); lueur((6.15,-.12,0),30)

def eclat(chemin):
    """Halo autour des zones tres lumineuses (petit post-traitement)."""
    import numpy as np
    im = bpy.data.images.load(chemin, check_existing=False); w, h = im.size; a = np.array(im.pixels[:], dtype=np.float32).reshape(h,w,4); rgb = a[...,:3]
    m = np.clip((rgb[...,2]-.80)/.2,0,1)*np.clip((rgb[...,2]-.62*rgb[...,0]-.18)/.2,0,1); H0, W0 = h, w; m = np.pad(m, ((h//6,h//6),(w//6,w//6))); h, w = m.shape; g = np.zeros((h,w),np.float32); fy, fx = np.fft.fftfreq(h)[:,None], np.fft.rfftfreq(w)[None]
    F_ = np.fft.rfft2(m)
    for s, k in ((.004,.75),(.013,.85),(.040,.8)): g += k*np.fft.irfft2(F_*np.exp(-2*(pi*s*W0)**2*(fx*fx+fy*fy)), s=(h,w)).astype(np.float32)
    g = g[H0//6:H0//6+H0, W0//6:W0//6+W0]; g = np.clip(g,0,1.2)[...,None]*np.array([.20,.46,1.],np.float32); a[...,:3] = 1-(1-rgb)*(1-np.clip(g,0,.95)); im.pixels = a.ravel(); im.filepath_raw = chemin; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)

def vapeur(nom, col, force, alpha):
    g = G(nom); lw = g.n('ShaderNodeLayerWeight'); g.p.inputs['Base Color'].default_value = (0,0,0,1); g.p.inputs['Emission Color'].default_value = (*col,1); g.p.inputs['Emission Strength'].default_value = force; g.p.inputs['Specular IOR Level'].default_value = 0
    g.l(g.op('MULTIPLY', g.op('MULTIPLY', g.op('SUBTRACT', 1., lw.outputs['Facing']), g.rampe(g.bruit(5,4), .35, .65, .3, 1)), alpha), g.p.inputs['Alpha']); return g.m
# ---- quatre habillages au choix : la peau de l'arme, aucune grosse piece en plus
def carrelage(nom):
    """Carreaux biseautes blancs des stations, joints noircis."""
    def b(g):
        s = g.n('ShaderNodeCombineXYZ'); g.l(axe(g,0), s.inputs[0]); g.l(axe(g,2), s.inputs[1])
        def brique(joint, doux):
            q = g.n('ShaderNodeTexBrick'); q.offset = .5; g.l(s.outputs[0], q.inputs['Vector'])
            for k, v in (('Scale',1),('Mortar Size',joint),('Mortar Smooth',doux),('Brick Width',.17),('Row Height',.085)): q.inputs[k].default_value = v
            return q.outputs['Fac']
        j = brique(.0035,.1); c = g.mel(g.rampe(g.bruit(3,6), .35, .7), (.66,.64,.56), (.42,.36,.25)); fe = g.op('MULTIPLY', g.rampe(cellules(g,7,True), .012, .0), g.rampe(g.bruit(2.5), .5, .56))
        return g.mel(fe, g.mel(j, c, (.030,.024,.018)), (.05,.035,.02)), g.op('ADD', g.op('MULTIPLY', j, .5), .10), cst(g,0), g.op('SUBTRACT', 1., brique(.017,1.))
    return usee(nom, b, nu=(.36,.30,.22), usure=.7, rouille=.35, coul=.35, coat=.8, force=.7, dist=.03)
def foudroye(nom, col=(.020,.021,.024), force=9, metal=.8, guimard=False):
    """Matiere calcinee, fendue par la foudre : la lumiere passe dans les fissures."""
    def b(g):
        n = g.n('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 4; n.inputs['Detail'].default_value = 8; g.l(g.pos.outputs['Position'], n.inputs['Vector'])
        s = g.n('ShaderNodeVectorMath', operation='SCALE'); s.inputs['Scale'].default_value = .34; g.l(n.outputs['Color'], s.inputs[0]); a = g.n('ShaderNodeVectorMath', operation='ADD'); g.l(g.pos.outputs['Position'], a.inputs[0]); g.l(s.outputs[0], a.inputs[1])
        def fente(ech, l):
            v = g.n('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = ech; g.l(a.outputs[0], v.inputs['Vector']); return g.rampe(v.outputs['Distance'], l, 0.)
        z = g.rampe(g.bruit(1.7,3), .47, .62)
        if guimard: z = g.rampe(g.op('ADD', g.op('MULTIPLY', g.rampe(axe(g,0), 1.3, 2.9), .55), g.op('MULTIPLY', g.bruit(2.2,3), .45)), .46, .66)      # la foudre vient des dynamos
        f = g.op('MAXIMUM', g.op('MULTIPLY', fente(2.6,.014), z), g.op('MULTIPLY', g.op('MULTIPLY', fente(7,.014), z), .30)); large = g.op('MULTIPLY', fente(2.6,.16), z)
        e = g.p.inputs['Emission Color']; e.default_value = (.10,.34,1,1); g.l(g.rampe(g.op('ADD', f, g.op('MULTIPLY', large, .012)), 0, 1, 0, force), g.p.inputs['Emission Strength'])
        k = g.bruit(26,6,.7)
        if guimard:                            # bronze vert patine, noirci au bord des fissures
            v = g.mel(g.rampe(g.bruit(3.5,8,.7), .38, .62), (.040,.115,.070), (.016,.045,.030)); v = g.mel(g.op('MULTIPLY', g.rampe(g.bruit(20,6), .5, .62), .5), v, (.075,.24,.16)); brule = g.op('MULTIPLY', fente(2.6,.24), z)
            return g.mel(brule, v, (.007,.007,.008)), g.rampe(k,.3,.7,.28,.6), cst(g,.75), g.op('SUBTRACT', k, g.op('MULTIPLY', large, .8))
        return g.mel(large, g.mel(g.rampe(k,.4,.65), col, x_(col,2.4)), (.004,.004,.005)), g.rampe(k,.3,.7,.42,.75), cst(g,metal), g.op('SUBTRACT', k, g.op('MULTIPLY', large, .8))
    return usee(nom, b, nu=(.20,.20,.21), usure=.6, rouille=.15, coul=.1, force=.7, dist=.03)
def livree(v):
    if v == 'B': bleu = peinture('email bleu', (.002,.030,.105), (.05,.05,.055), rouille=.8, coat=.4); return dict(SARCELLE=carrelage('carreaux'), CREME=bleu, PLAQUE=bleu)
    if v == 'C':
        o = dict(vert=1., oxyde=(.055,.20,.13), nu=(.62,.42,.18)); br = patine('bronze Guimard', (.040,.085,.052), **o); return dict(SARCELLE=br, CREME=br, PLAQUE=M['LAITON'], ENCRE=M['VIDE'], BOIS=noyer('acajou', (.085,.018,.008)))
    if v == 'D': fd = foudroye('tole foudroyee'); return dict(SARCELLE=fd, CREME=fd, PLAQUE=M['NOIR'], BOIS=noyer('bois calcine', (.016,.011,.009), coat=.25))
    if v == 'E': fd = foudroye('bronze foudroye', guimard=True, force=8); return dict(SARCELLE=fd, CREME=fd, PLAQUE=M['LAITON'], ENCRE=M['VIDE'], BOIS=noyer('acajou brule', (.050,.013,.007)))
    if v == 'F': n = fonte('fonte calcinee', (.022,.023,.026), nu=(.22,.22,.23), usure=.8, rouille=.12, coul=.1); return dict(SARCELLE=n, CREME=n, PLAQUE=M['NOIR'], BOIS=noyer('bois calcine', (.016,.011,.009), coat=.25))
    return {}
def habillage_A(): pass
def habillage_B():
    """Station de metro : carreaux blancs, cadre et plaque d'email bleu."""
    y = -.358; [cable([(a,y,z),(b,y,w)], .012, M['PLAQUE'], nom='frise') for a,z,b,w in ((1.30,-.065,2.79,-.065),(1.30,-.065,1.30,-.28),(1.30,-.28,1.68,-.486),(1.68,-.486,2.82,-.486))]
def habillage_C():
    """Fonte des entrees de metro : tiges coup de fouet en relief, boutons de laiton. (gravures du Blundergat)"""
    y = -.356
    def tige_v(p, r): cable([(a,y-.004*i,z) for i,(a,z) in enumerate(p)], r, M['LAITON'], [.45]+[1]*(len(p)-2)+[.35], 'coup de fouet', res=8)
    tige_v([(1.31,-.09),(1.40,-.20),(1.56,-.12),(1.70,-.095),(2.05,-.13),(2.40,-.105),(2.66,-.12),(2.80,-.21),(2.77,-.31),(2.69,-.29),(2.71,-.235)], .015)
    tige_v([(1.34,-.27),(1.48,-.345),(1.60,-.44),(1.86,-.475),(2.20,-.435),(2.52,-.47),(2.74,-.44),(2.85,-.34),(2.865,-.27)], .015); tige_v([(1.40,-.20),(1.42,-.29),(1.52,-.30),(1.545,-.235),(1.49,-.215)], .011)
    for a, z, r in ((2.71,-.235,.024),(1.49,-.215,.022),(2.865,-.26,.020)): sphere(r, (a,y-.01,z), M['LAITON'])
    y = -.366; tige_v([(1.29,.03),(1.31,.25),(1.38,.42),(1.55,.53),(1.70,.505),(1.755,.565),(1.68,.59)], .013); sphere(.020, (1.68,y-.02,.59), M['LAITON'])
def habillage_D(): lueur((2.2,-.62,-.18),2.0,.2)
def habillage_E():
    """C + D : la fonte Guimard, fendue par la foudre qui sort des dynamos."""
    habillage_C(); lueur((2.6,-.62,-.18),1.6,.2)
def habillage_F(): habillage_C()          # dessin de la fonte Guimard, couleurs de la foudroyee, sans fissures
# ---- l'autre cote : en jeu, le joueur voit surtout la gauche (+Y)
def boite_monde(o):
    p = [o.matrix_world @ Vector(c) for c in o.bound_box]; return [f(q[i] for q in p) for i in range(3) for f in (min, max)]
def deux_cotes():
    """Copie en face tout ce qui n'existe qu'a droite ; les textes font demi-tour et restent lisibles."""
    bpy.context.view_layer.update(); S = Matrix.Diagonal((1,-1,1,1)); O = list(bpy.context.scene.objects); B_ = {o: boite_monde(o) for o in O if o.type != 'LIGHT'}; n = 0
    for o in O:
        if o.type == 'LIGHT':
            if o.location.y > -.05 or o.location.x > NEZ: continue
        else:
            b = B_[o]
            if b[3] > -.03 or (b[0] > NEZ and o.data.materials and o.data.materials[0] in (M['ARC'],M['FILET'],M['GAINE'])): continue                     # piece centrale, ou eclair de la bouche
            m = [b[0],b[1],-b[3],-b[2],b[4],b[5]]
            if any(max(abs(u-v) for u, v in zip(m, q)) < .02 for q in B_.values()): continue             # deja en double
        c = o.copy(); bpy.context.scene.collection.objects.link(c); n += 1
        if o.type == 'FONT': x = (B_[o][0]+B_[o][1])/2; c.matrix_world = Matrix.Translation((x,0,0)) @ Matrix.Rotation(pi,4,'Z') @ Matrix.Translation((-x,0,0)) @ o.matrix_world
        else: c.matrix_world = S @ o.matrix_world
    print('copies a gauche', n, flush=True)
def retourner(chemin):
    import numpy as np
    im = bpy.data.images.load(chemin, check_existing=False); w, h = im.size; a = np.array(im.pixels[:], dtype=np.float32).reshape(h,w,4)[:,::-1]; im.pixels = a.ravel(); im.filepath_raw = chemin; im.file_format = 'PNG'; im.save(); bpy.data.images.remove(im)
CHOIX = dict(bouche='A', coeur='E', crosse='B', chargeur='D', habillage='F', canon='D')            # version retenue de chaque partie
def arme(**k):
    k = {**CHOIX, **k}
    matieres_pro(CREME=peinture('email creme', (.50,.44,.30), (.05,.05,.055), rouille=.9, coat=.5), SARCELLE=peinture('email metro', (.012,.13,.145), (.05,.05,.055), rouille=.9, coat=.5), GRIP=bakelite('poignee bakelite', (.05,.016,.010)), NOIR=fonte('fonte moteur', (.034,.037,.041)), ACIER=brosse('acier', rouille=.45), BOIS=noyer('latte de banquette', (.105,.038,.014)),
        ARC=simple('arc', (1,1,1), .5, 0, (.62,.80,1), 14), FILET=simple('filet', (.3,.5,1), .5, 0, (.16,.42,1), 5), FILAMENT=simple('filament', (.6,.8,1), .5, 0, (.30,.58,1), 7))
    M.update(PLASMA=vapeur('plasma', (.16,.14,1), 1.0, .16), ACIDE=simple('acide', (.01,.10,.14), .1, 0, (.02,.34,.70), .28), TENTACULE=simple('tentacule', (.3,.5,1), .5, 0, (.08,.24,1), 2.6), LUEUR=simple('lueur bleue', (.012,.016,.022), .6, .3, (.02,.12,1), .045), VERRE_NOIR=simple('verre brule', (.012,.010,.009), .12))
    g = G('gaine d arc'); lw = g.n('ShaderNodeLayerWeight'); g.p.inputs['Base Color'].default_value = (0,0,0,1); g.p.inputs['Emission Color'].default_value = (.05,.25,1,1); g.p.inputs['Emission Strength'].default_value = 4
    g.l(g.op('MULTIPLY', g.op('SUBTRACT', 1., lw.outputs['Facing']), .45), g.p.inputs['Alpha']); M['GAINE'] = g.m
    M.update(PLAQUE=M['SARCELLE'], ENCRE=M['BLANC']); M.update(livree(k['habillage']))
    chassis(dict(C=1.2,D=.95).get(k['crosse'],CROSSE)); corps(k['coeur'] == 'E'); [globals()[p+'_'+v]() for p, v in k.items()]; hausse(3.82,.62); deux_cotes()
F, B, H = (.10,-1,.12), (.75,-1,.22), (-.25,-1,.40)          # directions de camera : face, bouche, dessus arriere
DET = [((2.6,-.3,.0),F,5.8),((5.7,0,0),B,6.4),((4.4,0,-.25),(.45,-1,.3),5.6)]          # gros plans : point vise, direction, distance
ZOOM = dict(b=((5.55,0,.0),(.62,-1,.16),8.6), c=((2.92,-.2,.24),(.28,-1,.24),5.4), s=((1.35,0,-.45),(-.28,-1,.16),8.2), u=((3.95,0,-.62),(.34,-1,.06),7.0), p=((1.98,0,-.10),(-.10,-1,.16),7.4), t=((4.42,0,0),(.22,-1,.20),4.6))
PART = dict(b='bouche', c='coeur', s='crosse', u='chargeur', p='habillage', t='canon')       # vue "cA" = coeur version A en gros plan, "cAe" = la meme sur l'arme entiere
if __name__ == '__main__':
    dossier, larg, ech, vues = sys.argv[sys.argv.index('--')+1:][:4]; vues = vues.split(','); larg = int(larg); t = time.time(); res = (larg, larg*9//16)
    pos = lambda p, d, dist, f, o=72: (Vector(p)+Vector(d).normalized()*dist, o, os.path.join(dossier, f+'.png'), p)
    if vues == ['releve']:                                 # pas d'image : liste des pieces (x, y, z min et max) dans releve.txt
        from collections import defaultdict
        random.seed(52*10+ord('C')); vide(); arme(); bpy.context.view_layer.update(); g = defaultdict(list); dg = bpy.context.evaluated_depsgraph_get(); tri = neg = 0; O = list(bpy.context.scene.objects)
        for o in O:
            if o.type == 'LIGHT': g['LAMPE '+o.name.split('.')[0]].append([round(v,2) for v in o.location]); continue
            g[o.type+' '+o.name.split('.')[0]].append([round(v,2) for v in boite_monde(o)]); e = o.evaluated_get(dg); m = e.to_mesh(); m.calc_loop_triangles(); tri += len(m.loop_triangles); e.to_mesh_clear(); neg += o.matrix_world.determinant() < 0
        with open(os.path.join(dossier,'releve.txt'),'w',encoding='utf8') as h: h.write('triangles %d, objets %d, echelle negative %d\n' % (tri,len(O),neg)); [h.write('%s | %d | %s\n' % (n, len(g[n]), g[n][:14])) for n in sorted(g)]
        print('ARME 52C releve ok', flush=True); sys.exit(0)
    lots = {}                                              # une scene par version demandee
    for v in vues: lots.setdefault('miroir' if v in ('gauche','joueur') else (PART[v[0]], v[1]) if v[0] in PART else None, []).append(v)
    try:
        for var, vs in lots.items():
            random.seed(52*10+ord('C')); vide(); arme(**(dict([var]) if var and var != 'miroir' else {})); V_ = []
            if var == 'miroir':                                # vrai cote gauche : scene retournee devant le meme eclairage, puis image retournee
                bpy.context.view_layer.update(); S = Matrix.Diagonal((1,-1,1,1))
                for o in list(bpy.context.scene.objects): o.matrix_world = S @ o.matrix_world
                bpy.context.view_layer.update()
            cible, cam, foc = cadrer()
            if 'joueur' in vs: l = bpy.data.objects.new('l', bpy.data.lights.new('l','AREA')); l.data.energy = 900; l.data.size = 1.6; l.data.color = (1,.93,.84); bpy.context.scene.collection.objects.link(l); l.location = (-3,-6,6); l.rotation_euler = (Vector(cible)-l.location).to_track_quat('-Z','Y').to_euler()
            for v in vs:
                if v == 'joueur': c, ca, fo = cadrer(d=(-9,-8.6,4.4)); V_.append((ca, fo*1.15, os.path.join(dossier, v+'.png'), c))
                elif v in ('hero','gauche') or v[-1] == 'e': V_.append((cam, foc, os.path.join(dossier, v+'.png')))       
                elif v[0] == 'd': V_.append(pos(*DET[int(v[1])-1], v))
                else: V_.append(pos(*ZOOM[v[0]], v))
            studio(cible, V_, int(ech), res); [eclat(q[2]) for q in V_]; [retourner(q[2]) for q in V_ if var == 'miroir']
        print('ARME 52C ok %.0f s' % (time.time()-t), 'objets', len(bpy.context.scene.objects), flush=True)
    except Exception: print('ECHEC', flush=True); traceback.print_exc(); sys.stderr.flush(); sys.exit(1)
