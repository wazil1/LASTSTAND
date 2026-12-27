# Partie 1 du Croc : quatre propositions de crochet (A gaffe, B pince a glace, C esse, D dard).
from textures import *

def forge(pts, larg, haut, mat, nom='croc forge', vrille=None, n=26, ch=.42):
    """Barre forgee a section chanfreinee le long d'une courbe du plan xz.
    larg (epaisseur en y) et haut (dans le plan) : listes reparties sur la longueur. vrille = (t0, t1, tours)."""
    q = [Vector(p) for p in courbe([p if len(p) == 3 else (p[0], 0, p[1]) for p in pts], n)]
    L = [0]
    for a, b in zip(q, q[1:]): L.append(L[-1]+(b-a).length)
    def v(l, t):
        k = min(len(l)-1.0001, t*(len(l)-1)); i = int(k); return l[i]+(l[i+1]-l[i])*(k-i)
    bm = bmesh.new(); an = []
    for i, p in enumerate(q):
        t = L[i]/L[-1]; T = (q[min(i+1, len(q)-1)]-q[max(i-1, 0)]).normalized(); N = Vector((-T.z, 0, T.x)); N = (N-T*N.dot(T)).normalized(); B = N.cross(T)
        w, h = v(larg, t)*.56, v(haut, t)*.62; c = min(w, h)*ch; a = 0
        if vrille:
            u = max(0, min(1, (t-vrille[0])/(vrille[1]-vrille[0]))); a = 2*pi*vrille[2]*u
        s = [(w-c,h),(w,h-c),(w,-h+c),(w-c,-h),(-w+c,-h),(-w,-h+c),(-w,h-c),(-w+c,h)]
        an.append([bm.verts.new(p+B*(y*math.cos(a)-z*math.sin(a))+N*(y*math.sin(a)+z*math.cos(a))) for y, z in s])
    for A, C in zip(an, an[1:]):
        for k in range(8): bm.faces.new((A[k], A[(k+1)%8], C[(k+1)%8], C[k]))
    bm.faces.new(an[0]); bm.faces.new(an[-1])
    return depuis_bm(bm, nom, mat, .006, 2)

def manche(x0, x1, z, r):
    """Poignee en bois tourne du croc a main, viroles laiton."""
    L = x1-x0; p = [(0,r*.72),(.05,r*.95),(L*.22,r*1.08),(L*.5,r*.90),(L*.78,r*1.08),(L-.05,r*.95),(L,r*.72)]
    tour([(a,b) for a, b in courbe(p, 8)], M['BOIS'], (x0,0,z), n=64, nom='manche')
    for k in (-1,0,1): tour([(-.012,r*.955),(0,r*.90),(.012,r*.955)], M['VIDE'], (x0+L/2+k*.07,0,z), n=64, nom='rainure')
    for x in (x0, x1): tour([(-.06,r*.62),(-.05,r*.80),(.05,r*.84),(.06,r*.66)], M['LAITON'], (x,0,z), n=48, nom='virole')

def etrier(x, z, w=.20, l=.13):
    """Bride qui tient la barre sous le canon."""
    boite((x,0,(z-.38)/2-.02), (l,w*.9,abs(z+.38)+.10), M['NOIR'], .02, nom='etrier'); boite((x,0,z), (l*1.25,w*1.35,.24), M['NOIR'], .03, nom='machoire')
    for s in (-1,1): boulon(x, s*w*.675, z, .036, L=.012)

def pivot(x, z, r=.13, w=.36):
    for s in (-1,1): boite((x,s*w*.42,z*.86), (r*2.1,.05,.30), M['NOIR'], .02, nom='chape')
    tour([(-w/2-.03,r*.55),(-w/2,r*.75),(w/2,r*.75),(w/2+.03,r*.55)], M['LAITON'], (x,0,z), 'Y', nom='axe'); boulon(x, -w*.52, z, .05, L=.02)

def cuir_enroule(x0, x1, z, r, e=.030):
    n = int((x1-x0)/(e*1.7))
    for k in range(n): tore(r, e, M['CUIR'], (x0+k*e*1.7,0,z), (0,random.uniform(.05,.12),0), 'cuir enroule')

def croc_A(F):
    """La gaffe : le croc a main du boucher, couche sous les canons ; son manche est le garde-main."""
    z = -.60; manche(4.50, 5.48, z, .215); boite((4.40,0,z+.06), (.16,.34,.40), M['NOIR'], .03, nom='talon du manche')
    forge([(4.6,z),(5.5,z),(6.1,z),(6.55,z-.05),(6.95,z-.25),(7.40,z-.32),(7.80,z-.06),(7.88,z+.34),(7.68,z+.64),(7.32,z+.70)],
          [.17,.17,.17,.18,.19,.19,.18,.13,.07,.012], [.17,.17,.17,.18,.21,.25,.26,.21,.12,.012], F, vrille=(.24,.44,1.5))
    etrier(5.72, z); etrier(6.50, z)

def croc_B(F):
    """La pince a glace : deux crocs articules qui se referment devant la bouche."""
    for s in (1,-1):
        f = lambda p: [(x, .045+s*d) for x, d in p]
        forge(f([(4.55,.60),(4.95,.66),(5.35,.64),(5.9,.80),(6.5,.98),(7.05,.92),(7.42,.64),(7.46,.34),(7.26,.10)]),
              [.15,.17,.19,.18,.17,.16,.14,.09,.012], [.14,.17,.22,.21,.21,.23,.23,.16,.012], F, 'machoire pince')
        pivot(5.35, .045+s*.64); tore(.13, .035, F, (4.44,0,.045+s*.62), (0,0,pi/2), 'oeil')
        for x, d in ((6.30,.80),(6.62,.84)): pointe((x,0,.045+s*d), (.55,0,-s), .22, .055, 'POINTE')
    ressort((5.72,-.40,.60), (5.72,-.40,-.51), .055, .013, 15); [boite((5.72,-.33,.045+s*.60), (.09,.22,.09), M['NOIR'], .02) for s in (1,-1)]

def croc_C(F, perce=False):
    """L'esse : un seul S geant ; devant il croche, derriere il porte le pain de glace."""
    z = -.60
    forge(([(3.98,-1.10),(3.66,-1.34),(3.58,-1.70)] if perce else [(3.62,-1.14),(3.42,-1.44),(3.60,-1.74)]) + [(4.05,-1.86),(4.52,-1.74),(4.76,-1.40),(4.80,-1.02),(4.98,-.70),(5.35,z),(6.0,z),(6.55,z-.03),(7.0,z-.12),(7.40,z-.04),(7.64,z+.24),(7.60,z+.54),(7.36,z+.68),(7.08,z+.66)],
          [.012,.10,.16,.18,.19,.19,.18,.18,.18,.18,.18,.18,.18,.16,.12,.07,.012], [.012,.17,.23,.25,.25,.23,.20,.19,.18,.18,.19,.22,.25,.24,.18,.11,.012], F, 'esse')
    etrier(5.12, z-.02); etrier(6.42, z); cuir_enroule(5.28, 6.22, z, .105)

def croc_E(F):
    """Choix retenu : l'esse dont l'avant se fend en deux branches, une de chaque cote ; rien devant les canons."""
    z = -.60
    forge([(3.62,-1.14),(3.42,-1.44),(3.60,-1.74),(4.05,-1.86),(4.52,-1.74),(4.76,-1.40),(4.80,-1.02),(4.98,-.70),(5.35,z),(6.0,z),(6.56,z)],
          [.012,.10,.16,.18,.19,.19,.18,.18,.18,.18,.18,.20], [.012,.17,.23,.25,.25,.23,.20,.19,.18,.18,.19,.20], F, 'esse')
    for s in (-1,1):
        forge([(6.40,s*.06,z),(6.62,s*.15,z-.02),(6.86,s*.40,z-.08),(7.14,s*.60,z-.12),(7.44,s*.68,z-.02),(7.64,s*.68,z+.26),(7.60,s*.64,z+.56),(7.38,s*.60,z+.72),(7.08,s*.58,z+.72)],
              [.13,.15,.17,.17,.17,.15,.11,.07,.012], [.17,.19,.22,.25,.26,.24,.19,.11,.012], F, 'branche')
    etrier(5.12, z-.02); etrier(6.36, z); cuir_enroule(5.28, 6.18, z, .105)
    boite((6.54,0,z), (.20,.36,.27), M['NOIR'], .035, nom='fourche')
    for s in (-1,1): boulon(6.54, s*.18, z, .045, L=.015)
def croc_D(F):
    """Le dard : le croc arme au-dessus des canons, il se rabat comme une queue de scorpion."""
    forge([(3.72,.66),(4.0,.74),(4.45,1.02),(5.1,1.28),(5.85,1.38),(6.55,1.26),(7.10,.94),(7.36,.52),(7.30,.18),(7.06,-.06)],
          [.19,.21,.20,.19,.18,.18,.17,.15,.10,.012], [.22,.27,.25,.24,.24,.25,.26,.24,.16,.012], F, 'dard')
    pivot(4.02, .70, .16, .40); ressort((4.62,0,.56), (4.86,0,1.13), .10, .022, 6); boite((4.62,0,.55), (.24,.22,.07), M['NOIR'], .02)
    for x, z_, a in ((5.1,1.40,-.5),(5.6,1.50,-.25),(6.1,1.49,0),(6.55,1.38,.2)): pointe((x,0,z_-.02), (a*.6-.55,0,1), .24, .06, 'POINTE')
    chaine((5.86,-.02,1.26), (5.72,-.02,.56), .0, .02, 1.2)

CROCS = dict(A=croc_A, B=croc_B, C=croc_C, D=croc_D)
SANS = dict(A=('croc','dents','garde-main'), B=('croc','dents'), C=('croc','dents','garde-main'), D=('croc','dents'))
