# Quatre bouches a griffes, posees au bout des rails. Axe du canon : z = ZB.
from gyro import *
from coeurs import eclat, lueur, sans_ombre, accretion
ZB = .05

def rails(fin, mat='FORGE'):
    """Les deux bras forges qui partent de la roue ; fin = suite (x, rayon, demi-hauteur, demi-largeur) apres x=5.3."""
    for s in (1,-1):
        bras([(3.35,.10+s*1.12,.10,.16),(3.9,.10+s*.86,.16,.17),(4.5,.08+s*.52,.13,.15),(5.3,.06+s*.42,.115,.12)]+[(x,ZB+s*r,h,w) for x,r,h,w in fin], mat)
        for x, z in ((3.72,.98),(4.15,.74)): boulon(x, -.16, .09+s*z*.98, .05)
def tuyere(): tour([(5.5,.16),(5.95,.16),(6.01,.24),(6.09,.24),(6.15,.12),(6.30,.05)], M['LAITON'], (0,0,ZB))
def autour(a, *objs):
    R = Matrix.Translation((0,0,ZB)) @ Matrix.Rotation(a,4,'X')
    for o in objs: o.matrix_basis = R @ o.matrix_basis
def axe_y(x, z, r, L, mat, n=24): return tour([(-L/2,r*.85),(-L/2+.012,r),(L/2-.012,r),(L/2,r*.85)], M[mat], (x,0,z), 'Y', n, 'axe')
def micro(x, r=.055, z=ZB, n=12, e=9):
    """Rappel du trou noir : une bille de vide entre les pointes, un fil de lumiere, quelques miettes aspirees."""
    c = Vector((x,0,z)); g = G('neant bouche'); g.p.inputs['Base Color'].default_value = (0,0,0,1); g.p.inputs['Roughness'].default_value = 1; g.p.inputs['Specular IOR Level'].default_value = 0; sans_ombre(sphere(r, c, g.m))
    ha = eclat('halo bouche', (.45,.16,1), 7); o = tore(r*1.09, r*.045, ha, c); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((.5,-.85,.17)).to_track_quat('X','Z'); sans_ombre(o)
    accretion(c, r, (.30,.25,0), 140, 22, 7, 'accretion bouche')
    rd = random.Random(5)
    for k in range(n): t = rd.uniform(0,2*pi); q = rd.uniform(2.2,5)*r; boite(c+Vector((rd.uniform(-3,1.5)*r,q*math.cos(t),q*math.sin(t))), tuple(rd.uniform(.010,.034) for _ in range(3)), M[rd.choice(('OBS','VIF','FORGE'))], .002, (t,t*2,k), 'miette')
    lueur(c, e, r)

def faucilles():
    """A. Quatre faucilles forgees, crantees a l'interieur, qui se referment comme des serres."""
    tuyere(); q = [(5.62,.47,.13,.11),(6.05,.70,.15,.10),(6.60,.80,.13,.075),(7.10,.62,.085,.045),(7.42,.30,.040,.020),(7.50,.10,.004,.004)]; rails([(5.62,.47,.12,.11)])
    jante(.47, .15, .12, 'NOIR', (5.62,0,ZB)); C = courbe([Vector(p) for p in q], 9)
    for a in (0,R90,pi,-R90):
        L = [bras(q, 'GRIFFE', nom='faucille'), axe_y(5.74,.56,.085,.34,'LAITON',8), axe_y(5.74,.56,.05,.40,'VIF',6)]
        for i in range(17, 38, 4):
            p, h = C[i], C[min(i+1,len(C)-1)]; t = Vector((h[0]-p[0],0,h[1]-p[1])).normalized(); n = Vector((t.z,0,-t.x)); b = Vector((p[0],0,p[1]))+n*(p[2]-.03)
            o = tour([(-.03,.045),(.13,.004)], M['VIF'], b, n=4, nom='cran'); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (n-t*.9).normalized().to_track_quat('X','Z'); L.append(o)
        autour(a, *L)
    micro(7.38, .06)

def main_acier():
    """B. Une main de grue : cinq doigts articules a verins, ouverts, prets a saisir."""
    tuyere(); rails([(5.70,.46,.10,.10)]); jante(.47, .17, .15, 'NOIR', (5.72,0,ZB), gorge=.03); jante(.36, .08, .20, 'LAITON', (5.76,0,ZB))
    P = [(5.80,.47),(6.18,.86),(6.80,.90),(7.16,.62)]
    for k in range(5):
        L = []
        for (a, b), h, w, m in (((P[0],P[1]),.075,.075,'FORGE'),((P[1],P[2]),.062,.062,'SARCELLE'),):
            A_, B_ = Vector((a[0],a[1],h,w)), Vector((b[0],b[1],h*.85,w*.85)); mi = (A_+B_)/2; mi[2] *= .72; mi[3] *= .8; L.append(bras([tuple(A_),tuple(mi),tuple(B_)], m, nom='phalange'))
        L.append(bras([(P[2][0]-.02,P[2][1]+.01,.065,.05),(7.06,.80,.062,.042),(7.28,.52,.040,.024),(7.34,.22,.004,.004)], 'GRIFFE', nom='ongle'))
        for (x, z), r in zip(P[:3], (.095,.090,.080)): L += [axe_y(x,z,r,.20,'LAITON'), axe_y(x,z,r*.52,.26,'VIF',6)]
        for a, b, r in (((5.86,.70),(6.50,1.045),.034),((6.36,1.0),(6.93,1.0),.026)):
            a, b = Vector((a[0],0,a[1])), Vector((b[0],0,b[1])); L += [tige(a, a.lerp(b,.58), r, 'NOIR'), tige(a.lerp(b,.5), b, r*.55, 'VIF'), axe_y(a.x,a.z,r*1.25,.12,'VIF',12), axe_y(b.x,b.z,r*1.1,.12,'VIF',12)]
            L += [boite((b.x,0,b.z-.05),(.06,.07,.11),M['FORGE'],.01), boite((a.x,0,a.z-.05),(.07,.08,.12),M['FORGE'],.01)]
        L.append(cable([(5.62,.05,.56),(5.9,.10,.74),(6.2,.09,.98),(6.7,.08,.99)], .016, M['CUIVRE']))
        autour(R90+2*pi*k/5, *L)
    micro(7.00, .075, e=14)

def gueule():
    """C. Une gueule de piege : entonnoir de fonte, trois rangs de crocs tournes vers la gorge."""
    rails([(5.75,.50,.11,.12),(6.20,.76,.10,.12),(6.62,.90,.09,.11),(6.86,.90,.05,.08)]); pavillon([(5.45,.36),(5.75,.40),(6.10,.54),(6.45,.72),(6.72,.80)], .06, 'NOIR', z=ZB); jante(.80, .14, .09, 'FORGE', (6.74,0,ZB), gorge=.02); jante(.42, .10, .09, 'LAITON', (5.72,0,ZB))
    for k in range(12): t = 2*pi*k/12+.26; tige((6.70,.80*math.cos(t),ZB+.80*math.sin(t)), (6.86,.80*math.cos(t),ZB+.80*math.sin(t)), .030, 'VIF', 6); autour(t, bras([(5.78,.44,.03,.022),(6.10,.57,.035,.022),(6.45,.75,.035,.022),(6.64,.83,.03,.02)], 'FORGE', nom='nervure'))
    def rang(x, r, n, L, b, d, a0, mat='GRIFFE'):
        for k in range(n):
            q = [(x-.05,r+.02,b,b*.8),(x+L*.45,r-.02*L,b*.85,b*.62),(x+L*.85,r-d*.55,b*.45,b*.34),(x+L,r-d,.003,.003)]; autour(2*pi*k/n+a0, bras(q, mat, nom='croc', n=6))
    rang(6.80,.78,10,.56,.075,.52,R90); rang(6.48,.64,10,.40,.055,.42,R90+pi/10); rang(6.18,.50,9,.30,.042,.34,.2,'VIF')
    g = G('gorge'); g.p.inputs['Base Color'].default_value = (.002,.001,.004,1); disque(5.98,.46,g.m,z=ZB); sans_ombre(tour([(6.0,.30),(6.012,.30),(6.012,.36),(6.0,.36)], eclat('gorge v',(.24,.04,1),7), (0,0,ZB), n=72, ferme=True))
    micro(6.52, .10, e=6, n=8)
    for s in (-1,1): ressort((5.70,s*.52,ZB), (6.45,s*.90,ZB), .06, .014, 11, 'VIF'); tige((5.62,s*.48,ZB), (6.60,s*.97,ZB), .022, 'LAITON')

def vrille(seule=False):
    """D. Le metal lui-meme est tordu : six rails aspires en spirale vers un point, qui se dechirent au bout."""
    if not seule: rails([(5.62,.46,.11,.11)]); jante(.47, .16, .14, 'NOIR', (5.66,0,ZB), gorge=.03)
    tuyere(); rd = random.Random(9); n = 46
    def f(t, a): r = (.46+.40*math.sin(pi*min(1,t*1.02)))*(1-t**2.6)+.035; w = a+3.0*t**1.55; return Vector((5.60+1.88*t, r*math.cos(w), ZB+r*math.sin(w)))
    for k in range(6):
        a = R90+2*pi*k/6; bm = bmesh.new(); an = []
        for i in range(n+1):
            t = i/n; p = f(t,a); T = (f(min(1,t+.01),a)-f(max(0,t-.01),a)).normalized(); O = Vector((0,p.y,p.z-ZB)).normalized(); O = (O-T*O.dot(T)).normalized(); S_ = T.cross(O); h = .080*(1-t)**.7+.004; w = .095*(1-t)**.6+.004; c = min(h,w)*.35
            an.append([bm.verts.new(p+O*u+S_*v) for u, v in ((h,w-c),(h-c,w),(-h+c,w),(-h,w-c),(-h,-w+c),(-h+c,-w),(h-c,-w),(h,-w+c))])
        for A, B in zip(an, an[1:]): [bm.faces.new((A[j],A[(j+1)%8],B[(j+1)%8],B[j])) for j in range(8)]
        bm.faces.new(an[0]); bm.faces.new(an[-1][::-1]); depuis_bm(bm, 'rail tordu', M['GRIFFE'], .010, 2)
        for j in range(3): t = rd.uniform(.55,.9); p = f(t,a); O = Vector((0,p.y,p.z-ZB)).normalized(); T = (f(t+.02,a)-p).normalized(); pointe(p+O*.02, (T+O*rd.uniform(.5,1.1)), rd.uniform(.09,.17), .022, 'VIF', 4)
        boulon_ = tige(f(.03,a)+Vector((0,0,0)), f(.03,a)+Vector((0,f(.03,a).y,f(.03,a).z-ZB)).normalized()*.12, .032, 'VIF', 6)
    for x, R_, t in ((6.25,.40,.18),(6.72,.36,-.25)): o = jante(R_, .045, .035, 'CUIVRE', (x,0,ZB), Matrix.Rotation(t,4,'Y') @ Matrix.Rotation(t*.8,4,'Z'))
    micro(7.40, .06)
