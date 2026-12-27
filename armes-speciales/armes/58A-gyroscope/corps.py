# Quatre corps mecaniques entre la roue (x=3.95) et le collier des griffes (x=5.60). Axe : z = ZC.
from gyro import *
from gyro import _face, _ecrit
ZC = .07; O = Vector((0,0,ZC))

def T(o, a): o.matrix_basis = Matrix.Translation(O) @ Matrix.Rotation(a,4,'X') @ o.matrix_basis; return o
def pol(x, r, a): return Vector((x, r*math.cos(a), ZC+r*math.sin(a)))
def cou(): tour([(3.86,.24),(3.95,.30),(4.05,.30),(4.1,.22),(4.40,.22)], M['NOIR'], O); tour([(5.42,.20),(5.62,.20)], M['NOIR'], O)
def tress(*pts, r=.036, mat='TRESSE'):
    pts = [Vector(p) for p in pts]; cable(pts, r, M[mat])
    for a, b in ((pts[0],pts[1]),(pts[-1],pts[-2])): d = (b-a).normalized(); tige(a-d*.03, a+d*.07, r*1.5, 'LAITON', 6)
def bride(p, d, r, n=6, mat='LAITON'):
    d = Vector(d).normalized(); p = Vector(p); tige(p-d*.028, p+d*.028, r*1.55, mat, 32, nom='bride'); q = d.to_track_quat('X','Z')
    for k in range(n): t = 2*pi*k/n; e = q @ Vector((0,math.cos(t),math.sin(t))); tige(p+e*r*1.28-d*.045, p+e*r*1.28+d*.045, r*.17, 'VIF', 6)

def dynamo():
    """A. Moteur de traction : bobinages de cuivre a nu entre deux flasques, boite a bornes en porcelaine."""
    cou()
    for x, s in ((4.36,1),(5.32,-1)):
        tour([(x-s*.16,.24),(x-s*.13,.36),(x-s*.05,.47),(x+s*.09,.49),(x+s*.12,.45),(x+s*.12,.30)][::s], M['SARCELLE'], O, n=64, nom='flasque'); jante(.485, .05, .035, 'NOIR', (x+s*.05,0,ZC))
        for k in range(12): a = 2*pi*k/12+.13; tige(pol(x-s*.02,.465,a), pol(x+s*.13,.465,a), .022, 'VIF', 6); T(boite((x-s*.09,0,.425), (.055,.10,.05), M['VIDE'], .015, (0,s*.75,0), 'ouie'), a)
    tour([(4.45,.33),(5.24,.33)], M['NOIR'], O)
    for k in range(9):
        a = 2*pi*k/9+.2
        for j in range(5):
            h = .055+.052*j; R = .455-.012*j; x0, x1 = 4.62-.030*j, 5.06+.030*j; pts = [pol(x0,R,a-h),pol((x0+x1)/2,R+.012,a-h),pol(x1,R,a-h),pol(x1+.03,R-.02,a),pol(x1,R,a+h),pol((x0+x1)/2,R+.012,a+h),pol(x0,R,a+h),pol(x0-.03,R-.02,a)]
            cable(pts, .0165, M['CUIVRE'], nom='bobinage', cyc=True, res=6)
        for x in (4.70,4.98): T(boite((x,0,.462), (.045,.30,.022), M['CREME'], .008, nom='ruban'), a-R90)
    boite((4.84,-.50,.17), (.62,.13,.34), M['BAKE'], .025, nom='boite a bornes'); boite((4.84,-.45,.17), (.70,.06,.42), M['NOIR'], .015)
    for k in range(3): x = 4.64+k*.20; o = ondule(0,.13,.036,.024,3,'CERAM',(x,-.56,.09),'Y',24); tour([(.12,.022),(.19,.022),(.20,.014)], M['LAITON'], (x,-.56,.09), 'Y', 6)
    plaque(4.90, .272, .44, .10, -.574, ['DYNAMO N° 58'], t=.045)
    tress((3.57,-.19,.73),(3.85,-.36,.62),(4.32,-.64,.36),(4.64,-.76,.09), r=.032); tress((4.84,-.76,.09),(5.08,-.80,-.06),(5.40,-.62,-.12),(5.60,-.40,-.04), r=.032); tress((5.04,-.76,.09),(5.25,-.74,.12),(5.45,-.56,.16),(5.60,-.38,.20), r=.032, mat='GOMME')
    anneau_visee(4.5, .62, .10)

def tuyauterie():
    """B. Tuyaux de bronze enroules autour du canon, brides boulonnees, volant et manometre."""
    cou(); tour([(4.05,.22),(5.55,.22)], M['FORGE'], O)
    for x in (4.22,5.40): tour([(x-.07,.36),(x-.05,.40),(x+.05,.40),(x+.07,.36)], M['SARCELLE'], O, n=48); [tige(pol(x-.09,.33,2*pi*k/10), pol(x+.09,.33,2*pi*k/10), .022, 'VIF', 6) for k in range(10)]
    for k, (a0, tours, r, m, R) in enumerate(((pi+.55,1.15,.088,'BRONZE',.40),(pi+.55+2.09,1.15,.088,'BRONZE',.40),(pi+.55+4.18,1.15,.070,'CUIVRE',.38))):
        q = [pol(4.27,.27,a0),pol(4.36,.33,a0)]+[pol(4.46+.72*t, R+.03*math.sin(pi*t), a0+2*pi*tours*t) for t in [i/16 for i in range(17)]]; f = a0+2*pi*tours; q += [pol(5.28,.33,f),pol(5.36,.27,f)]
        cable(q, r, M[m], nom='tuyau', res=8)
        for i in (5,11,16): bride(q[i], q[i+1]-q[i-1], r)
    tuyau([(4.18,-.42,-.10),(4.30,-.66,-.16),(4.75,-.74,-.18),(5.10,-.70,-.10),(5.38,-.42,-.06)], .036, 'CUIVRE'); tuyau([(5.06,-.71,-.12),(5.07,-.66,-.02),(5.06,-.54,.08)], .024, 'CUIVRE')
    volant(4.56, -.80, .10, .17); tour([(-.02,.06),(.20,.05),(.26,.07),(.30,.07)], M['LAITON'], (4.56,-.52,.10), 'Y', 12); manometre(5.06, -.58, .22, .15, 2.1); tige((5.06,-.42,.22),(5.06,-.60,.22), .05, 'LAITON', 8)
    tress((3.57,-.19,.73),(3.80,-.34,.60),(4.05,-.42,.34),(4.18,-.40,.16)); anneau_visee(4.5, .62, .10)

def roue_dentee(x, y, z, R, n, mat='LAITON', w=.05, rayons=5, phase=0, moyeu=True):
    h = 2*pi*R/n*.5; e = min(.09, R*.26); jante(R-e/2, e, w/2, mat, (x,y,z), Matrix.Rotation(-R90,4,'Z'), n=72, nom='roue dentee')
    for k in range(n): t = 2*pi*k/n+phase; boite((x+(R+h*.40)*math.cos(t),y,z+(R+h*.40)*math.sin(t)), (h*1.15,w,h*.92), M[mat], .006, (0,-t,0), 'dent')
    for k in range(rayons): t = 2*pi*k/rayons+phase; boite((x+(R-e)*.5*math.cos(t),y,z+(R-e)*.5*math.sin(t)), (R-e,w*.55,R*.13), M[mat], .008, (0,-t,0), 'rayon')
    if moyeu: tour([(-w*.9,R*.20),(w*.9,R*.20)], M[mat], (x,y,z), 'Y', 32); tour([(-w*2,R*.09),(w*1.5,R*.09),(w*1.9,R*.05)], M['VIF'], (x,y,z), 'Y', 16)

def horlogerie():
    """C. Mouvement d'horloge de gare a ciel ouvert : c'est lui qui lance les anneaux."""
    cou(); tour([(4.35,.20),(5.50,.20)], M['FORGE'], O)
    ct = lisse([(4.06,.22),(4.24,.42),(4.60,.50),(5.05,.44),(5.45,.36),(5.52,.06),(5.42,-.26),(5.0,-.36),(4.5,-.38),(4.15,-.28)], 6); profil(ct, .05, M['SARCELLE'], 'platine', y=-.27, bev=.015); profil(ct, .05, M['SARCELLE'], 'platine', y=.27, bev=.015)
    A = (4.42,-.40,.12); roue_dentee(*A, .34, 40, rayons=6)
    d = .34+.125+.012; b = -.35; P1 = (4.42+d*math.cos(b),-.40,.12+d*math.sin(b)); roue_dentee(*P1, .125, 15, 'VIF', rayons=0, phase=b+pi/15)
    B_ = (P1[0],-.50,P1[2]); roue_dentee(*B_, .24, 30, 'BRONZE', rayons=5); d2 = .24+.10+.012; c2 = .62; P2 = (B_[0]+d2*math.cos(c2),-.50,B_[2]+d2*math.sin(c2)); roue_dentee(*P2, .10, 13, 'VIF', rayons=0); roue_dentee(P2[0],-.40,P2[2], .17, 24, rayons=4)
    # barillet : ressort en spirale dans un tambour ouvert, pose sur la grande roue
    jante(.20, .03, .06, 'NOIR', (4.42,-.50,.12), Matrix.Rotation(-R90,4,'Z')); cable([(4.42+(.035+.0215*t)*math.cos(t*1.0),-.53,.12+(.035+.0215*t)*math.sin(t*1.0)) for t in [k*.0+k*.35 for k in range(21)]], .009, M['BLEU'], nom='ressort moteur', res=6)
    # pont a trois bras, rubis, piliers
    for p, q in (((4.42,.12),(4.24,.44)),((4.42,.12),(4.13,-.14)),((B_[0],B_[2]),(4.70,-.36)),((B_[0],B_[2]),(5.30,-.22)),((P2[0],P2[2]),(5.42,.30)),((P2[0],P2[2]),(4.92,.42))):
        m = ((p[0]+q[0])/2,(p[1]+q[1])/2); bras([(p[0],p[1],.050,.018),(m[0],m[1],.026,.018),(q[0],q[1],.045,.018)], 'NOIR', y=-.60, nom='pont'); tige((q[0],-.29,q[1]),(q[0],-.60,q[1]), .030, 'LAITON', 16); vis(q[0],-.618,q[1], M['VIF'], M['VIDE'], .034)
    for p in ((4.42,.12),(B_[0],B_[2]),(P2[0],P2[2])): tour([(0,.050),(.02,.050),(.03,.040)], M['LAITON'], (p[0],-.615,p[1]), 'Y', 24); sphere(.020, (p[0],-.645,p[1]), M['RUBIS'], (1,.5,1))
    # renvoi d'angle vers la roue du gyroscope
    for k in range(18): t = 2*pi*k/18; T(boite((4.13,0,.285), (.09,.045,.05), M['LAITON'], .006, (0,-.35,0), 'dent'), t)
    tour([(4.06,.30),(4.18,.25),(4.2,.2)], M['LAITON'], O, n=48); anneau_visee(4.5, .62, .10)
    tress((3.57,-.19,.73),(3.80,-.30,.66),(4.02,-.32,.54),(4.18,-.29,.40), r=.030)

def moteur():
    """D. Moteur rotatif d'avion de 14-18 : six cylindres a ailettes en etoile, tuyaux d'admission, bougies."""
    cou(); tour([(4.30,.22),(4.36,.31),(4.58,.33),(4.62,.36),(5.10,.36),(5.14,.33),(5.30,.30),(5.44,.22)], M['SARCELLE'], O, n=64, nom='carter')
    for x in (4.62,5.10): [tige(pol(x-.05,.335,2*pi*k/16), pol(x+.05,.335,2*pi*k/16), .017, 'VIF', 6) for k in range(16)]
    for a in (0,.72,-.72,pi,pi+.72,pi-.72):
        L = []; b = a-R90; x = 4.86
        L.append(tour([(.30,.19),(.36,.19),(.36,.155)], M['NOIR'], (x,0,0), 'Z', 40)); q = []
        for k in range(9): z = .37+k*.040; R = .185-.004*k; q += [(z,.130),(z+.006,R),(z+.017,R),(z+.023,.130)]
        L.append(tour(q, M['CULASSE'], (x,0,0), 'Z', 48, 'cylindre')); L.append(tour([(.73,.13),(.745,.165),(.79,.165),(.83,.12),(.84,.05)], M['VIF'], (x,0,0), 'Z', 40, 'culasse'))
        for s in (-1,1): L += [tige((x+.12*s*.6+.19,.05*s,.30), (x+.13,.05*s,.80), .012, 'VIF', 10), tige((x+.08,.05*s,.845),(x+.17,.05*s,.80), .020, 'LAITON', 8)]
        L.append(cable([(x-.33,0,.24),(x-.33,.02,.40),(x-.27,.02,.62),(x-.17,0,.74),(x-.08,0,.76)], .042, M['BRONZE'], nom='admission')); L.append(tige((x-.02,0,.82),(x-.02,0,.875), .036, 'LAITON', 6)); L.append(tour([(.87,.026),(.89,.034),(.905,.024),(.92,.032),(.95,.018)], M['CERAM'], (x-.02,0,0), 'Z', 20, 'bougie'))
        L.append(cable([(x-.02,0,.94),(x-.10,.03,1.0),(x-.30,.05,.80),(x-.42,.04,.45),(x-.44,.02,.27)], .012, M['TRESSE'], nom='fil bougie'))
        for o in L: T(o, b)
    jante(.245, .05, .07, 'LAITON', (4.42,0,ZC))
    tress((3.57,-.19,.73),(3.80,-.34,.62),(4.05,-.36,.40),(4.22,-.28,.22)); anneau_visee(4.28, .74, .10)
