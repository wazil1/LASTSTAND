# Partie 5 : quatre arrieres complets (crosse, poignee, detente, prise avant). La roue : centre (2.75, .10), les barres la cerclent jusqu'au rayon 1.43.
import os, sys; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'outils'))
from gyro import *
from gyro import _face
from liaisons import balaye, coupe, lissage
import plugins as pl

def arc(a0, a1, r=1.44, n=14): return [(2.75+r*math.cos(math.radians(a0+(a1-a0)*k/n)), .10+r*math.sin(math.radians(a0+(a1-a0)*k/n))) for k in range(n+1)]
def rond(pts, n=6): return [tuple(p) for p in courbe(pts, n)]
def rosette(x, z, y, r=.05): _face(tour([(0,r*1.25),(.018,r*1.2),(.03,r*.8)], M['LAITON'], (x,y,z), n=28), -1); vis(x, y-.018, z, M['VIF'], M['VIDE'], r*.62)
def lacage(P, ry, rz, n, r=.030, mat='CUIR', inc=.03):
    """Laniere serree autour d'une piece : P = ligne centrale (x, z)."""
    C = courbe([Vector((x,0,z)) for x, z in P], 12)
    for k in range(n):
        p = Vector(C[int(k*(len(C)-2)/max(1,n-1))]); q = Vector(C[int(k*(len(C)-2)/max(1,n-1))+1]); t = (q-p).normalized(); no = Vector((-t.z,0,t.x)); cable([p+no*rz*math.sin(a)+Vector((0,ry*math.cos(a),0))+t*inc*math.sin(a+.6) for a in [2*pi*j/8 for j in range(8)]], r, M[mat], nom='laniere', cyc=True, res=8)
def patin(x, z0, z1, l, mat='GOMME'):
    """Plaque d'epaule courbe, acier plus semelle striee."""
    h = z1-z0; f = lambda t: x+.10*math.sin(pi*t)-.02; D = [(f(k/12), z0+h*k/12) for k in range(13)]
    profil([(a+.07,b) for a, b in D]+[(a,b) for a, b in D[::-1]], l*.96, M['FORGE'], 'couche', bev=.012); profil([(a+.005,b) for a, b in D]+[(a-.11,b) for a, b in D[::-1]], l, M[mat], 'semelle', bev=.035, seg=4)
    for k in range(9): t = .10+.80*k/8; boite((f(t)-.108, 0, z0+h*t), (.03,l*.90,.022), M['VIDE'], .004, (0,-.35*math.cos(pi*t),0), 'strie')
def sous_garde(x0, x1, z=-1.30):
    profil([(x0,z+.10),(x1,z+.10),(x1+.10,z+.02),(x1-.02,z-.08),(x0+.04,z-.08),(x0-.06,z+.02)], .34, M['NOIR'], 'selle', bev=.025)
    for x in (x0+.10, x1-.06): boulon(x, -.17, z+.02, .032)

def monture():
    """A. Vraie monture de fusil en noyer, d'un seul bloc avec la poignee, evidee, garnie de cuir et de laiton."""
    dos = rond([(-.02,.02),(.40,.10),(.82,.16),(1.16,.42),(1.44,.72)])[:-1]; dessous = rond([(2.52,-1.34),(2.66,-1.44),(2.68,-1.66),(2.56,-2.02),(2.50,-2.34),(2.34,-2.46),(2.08,-2.40),(2.00,-2.24),(2.08,-1.90),(2.04,-1.60),(1.80,-1.40),(1.36,-1.22),(.80,-1.18),(.30,-1.32),(.0,-1.42)])
    o = profil(dos+arc(154,261)+dessous+[(.04,-.95),(.05,-.45)], .46, M['BOIS'], 'monture', bev=0); trou = lisse([(.40,-.36),(.86,-.34),(1.12,-.50),(1.10,-.78),(.84,-.90),(.42,-.98),(.32,-.70)], 6); coupe(o, profil(trou, 2, None, 'outil', bev=0), bev=.075)
    for s in (-1,1): cable([(x,s*.225,z) for x, z in [(.735+(x-.735)*1.09,-.65+(z+.65)*1.10) for x, z in trou][::2]], .020, M['LAITON'], nom='jonc', cyc=True, res=6)
    patin(-.04, -1.42, .03, .48); sous_garde(2.62, 3.36); pontet(2.74, -1.36)
    lacage([(.30,-.13),(.60,-.09),(.92,-.03)], .245, .22, 11, .034); profil(rond([(.24,.08),(.55,.13),(.98,.24)])+rond([(.98,.32),(.55,.24),(.24,.15)]), .40, M['CUIR'], 'appui joue', bev=.04, seg=4)
    plaque(1.66, -1.10, .62, .20, -.232, ['MODELE 58','ST-ETIENNE'], t=.055); [rosette(x, z, -.23) for x, z in ((1.40,.42),(1.24,-.10),(2.30,-1.52))]
    for k in range(9): z = -1.72-k*.068; cable([(2.10-.018*k*(k<5),-.17,z+.02),(2.32,-.238,z),(2.56-.012*k,-.17,z-.02)], .011, M['VIDE'], nom='quadrillage', res=6)
    garde(cuirs=True)

def garde(cuirs=False):
    """Prise avant en bois, plaquee sous les barres."""
    P = [(4.18,-.80),(4.72,-.62),(5.36,-.50)]; profil(lisse([(4.16,-.76),(4.75,-.57),(5.40,-.46),(5.50,-.64),(5.20,-.90),(4.62,-1.06),(4.14,-1.04)],5), .40, M['BOIS'], 'garde-main', bev=.11, seg=6)
    if cuirs: lacage([(4.52,-.84),(4.84,-.77),(5.12,-.70)], .215, .215, 9, .032)
    for x, z in ((4.26,-.92),(5.34,-.62)): rosette(x, z, -.20, .04)

def squelette():
    """B. Les six barres ne s'arretent plus : elles partent de l'epaule, cerclent la roue et finissent en griffes."""
    patin(-.02, -1.14, .30, .50)
    lacage([(.30,.205),(.62,.275),(.98,.43)], .285, .085, 15, .034); lacage([(.26,-.945),(.48,-.90)], .285, .085, 5, .034)
    for x, z0, z1 in ((.16,-.95,.19),): bras([(x,z0,.05,.20),(x+.07,(z0+z1)/2,.035,.12),(x,z1,.05,.20)], 'FORGE', nom='montant')
    bras([(.22,-.84,.065,.10),(.80,-.38,.045,.07),(1.46,.06,.075,.12)], 'FORGE', y=-.05, nom='jambe'); bras([(.20,.10,.065,.10),(.80,-.38,.045,.07),(1.52,-.50,.075,.12)], 'FORGE', y=.05, nom='jambe'); tour([(-.17,.13),(-.15,.16),(.15,.16),(.17,.13)], M['LAITON'], (.80,0,-.38), 'Y', 40); vis(.80,-.17,-.38,M['VIF'],M['VIDE'],.075)
    for x, z in ((1.12,.52),(1.10,-.87)): boite((x,0,z), (.11,.50,.17), M['NOIR'], .02, (0,-.62 if z > 0 else .05,0), 'bride'); boulon(x, -.25, z, .036)
    sous_garde(2.06, 3.36); pontet(2.80, -1.36); poignee_acier(2.30, -1.36); lacage([(4.42,-.70),(4.78,-.60),(5.14,-.53)], .30, .115, 14, .036)
def _depart(s, yo):
    return [Vector(p) for p in (((.04,yo*1.15,.16),(.50,yo*1.15,.245),(.95,yo*1.05,.42),(1.40,yo,.76)) if s > 0 else ((.04,yo*1.15,-.98),(.55,yo*1.15,-.885),(1.10,yo*1.05,-.87),(1.66,yo,-1.02)))]
squelette.depart = _depart

def poignee_acier(x, z):
    """Poignee a armature d'acier, plaquettes de bakelite vissees."""
    c = lisse([(0,0),(.46,0),(.44,-.24),(.33,-.52),(.27,-.86),(.14,-.99),(-.14,-.94),(-.18,-.80),(-.04,-.50),(.02,-.22)], 6); profil([(x+a,z+b) for a, b in c], .24, M['FORGE'], 'armature', bev=.03)
    for s in (-1,1): profil([(x+.12+(a-.12)*.80,z-.50+(b+.50)*.84) for a, b in c], .10, M['BAKE'], 'plaquette', y=s*.145, bev=.035, seg=5)
    for k in range(8): q = -.24-k*.070; boite((x+.21+q*.30, -.197, z+q), (.24-.010*k,.012,.020), M['VIDE'], .004, (0,.12,0), 'strie')
    rosette(x+.23, z-.15, -.19, .038); rosette(x+.03, z-.84, -.19, .038)

def pogne():
    """C. Plus de crosse : une grosse poignee courbe de revolver a l'arriere, une poignee droite devant, une anse au-dessus."""
    ext = [(1.52,-.62),(1.76,-.98),(2.10,-1.28),(2.06,-1.46),(1.76,-1.66),(1.46,-2.06),(1.24,-2.50),(.98,-2.70),(.62,-2.62),(.50,-2.34),(.70,-1.94),(1.00,-1.48),(1.12,-1.02),(1.20,-.66),(1.34,-.50)]
    profil(lisse(ext, 6), .44, M['GRIP'], 'pogne', bev=.13, seg=6); profil(rond([(.44,-2.40),(.58,-2.72),(.96,-2.82),(1.28,-2.58)])+rond([(1.23,-2.46),(.96,-2.68),(.64,-2.60),(.53,-2.34)]), .40, M['LAITON'], 'calotte', bev=.03); rosette(1.30, -1.08, -.21); rosette(.92, -2.36, -.21)
    bras([(2.75+1.47*math.cos(a),.10+1.47*math.sin(a),.05,.20) for a in [math.radians(k) for k in (150,170,190,210,230,250,264)]], 'FORGE', n=6, nom='ferrure'); tour([(-.02,.05),(.05,.05),(.05,.30),(.12,.32),(.20,.30),(.24,.20),(.26,.08),(.36,.06)][::-1], M['LAITON'], (1.40,0,.10), n=48).rotation_euler = (0,0,pi)
    cable([(1.09,0,.10),(.96,0,.23),(.83,0,.10),(.96,0,-.03)], .030, M['VIF'], nom='anneau', cyc=True)
    sous_garde(2.10, 3.10, -1.36); pontet(2.16, -1.42)
    P = [(1.95,1.32),(2.10,1.74),(2.50,1.93),(3.05,1.90),(3.45,1.66),(3.62,1.26)]; bras([(x,z,.05,.085) for x, z in P], 'FORGE', nom='anse'); lacage([(2.32,1.87),(2.72,1.95),(3.14,1.86)], .125, .095, 17, .032)
    manche(4.72, -.60)
def manche(x, z):
    """Poignee droite tournee, bois et laiton."""
    boite((x,0,z-.02), (.52,.44,.14), M['NOIR'], .03, (0,-.20,0)); tour([(0,.10),(.03,.17),(.10,.17),(.13,.145)], M['LAITON'], (x,0,z-.20), 'Z', 40)
    tour([(-.98,.10),(-.94,.165),(-.84,.185),(-.66,.165),(-.46,.150),(-.24,.165),(-.12,.150),(-.10,.12)], M['BOIS'], (x,0,z-.06), 'Z', 48, 'manche'); tour([(-1.06,.08),(-1.04,.15),(-.96,.17),(-.94,.15)], M['LAITON'], (x,0,z-.06), 'Z', 40)
    for k in range(5): tore(.158, .012, M['VIDE'], (x,0,z-.44-k*.09), (0,R90,0))

def frein():
    """D. Frein de recul d'artillerie : deux verins et leurs ressorts entre la roue et une epauliere de cuir."""
    bras([(2.75+1.47*math.cos(a),.10+1.47*math.sin(a),.055,.20) for a in [math.radians(k) for k in (138,152,166,180,194,208,222)]], 'FORGE', n=6, nom='berceau')
    for s in (1,-1):
        z = .10+s*.44; tour([(.60,.13),(.62,.17),(.70,.17),(.72,.145),(1.24,.145),(1.26,.18),(1.36,.18),(1.40,.12)], M['SARCELLE'], (0,0,z), n=48, nom='verin'); tour([(.54,.09),(.56,.13),(.62,.13),(.62,.09)], M['LAITON'], (0,0,z), n=6)
        tige((.02,0,z),(.62,0,z), .055, 'VIF'); pl.ressort_vrai((.10,0,z), (1,0,0), .115, .46, 6, .021, M['CUIVRE']); tour([(.02,.09),(.06,.15),(.10,.15)], M['NOIR'], (0,0,z), n=40)
        for k in range(8): a = 2*pi*k/8; tige((1.235,.160*math.cos(a),z+.160*math.sin(a)),(1.29,.160*math.cos(a),z+.160*math.sin(a)), .018, 'VIF', 6)
    boite((.98,0,.10), (.20,.24,.62), M['NOIR'], .03, nom='entretoise'); manometre(.98, -.12, .10, .15, 1.1); tuyau([(.80,-.14,.54),(.76,-.24,.40),(.86,-.22,.22),(.94,-.14,.14)], .022, 'CUIVRE'); tuyau([(.80,-.14,-.34),(.74,-.24,-.20),(.84,-.22,-.04),(.94,-.14,.04)], .022, 'CUIVRE')
    C = [(-.18,.98,.045,.26),(-.02,.66,.055,.27),(.03,.10,.060,.27),(-.03,-.52,.055,.27),(-.22,-.98,.045,.26)]; bras(C, 'FORGE', n=8, nom='epauliere'); profil(rond([(-.24,.96),(-.09,.64),(-.04,.10),(-.10,-.50),(-.28,-.94)])+rond([(-.42,-.88),(-.27,-.48),(-.21,.10),(-.25,.60),(-.36,.88)]), .56, M['CUIR'], 'coussin', bev=.065, seg=6)
    for k in range(9): z = .74-k*.16; x = -.02-.30*((z-.10)/1.0)**2; _face(tour([(0,.022),(.012,.020),(.02,.01)], M['LAITON'], (x-.06,-.275,z), n=16), -1)
    sous_garde(2.06, 3.36); pontet(2.80, -1.36); poignee_acier(2.30, -1.36)
    profil([(4.30,-.72),(4.66,-.56),(5.24,-.46),(5.30,-.62),(5.10,-.76),(4.40,-.90)], .34, M['NOIR'], 'support', bev=.03); poignee_acier(4.56, -.76)

def pogne_frein(angle=38):
    """C dans le style de D : pas de crosse, une grosse poignee courbe montee sur deux verins a ressort, couchee vers l'arriere. angle : pente sous l'horizontale."""
    bras([(2.75+1.47*math.cos(a),.10+1.47*math.sin(a),.055,.20) for a in [math.radians(k) for k in (146,162,178,194,210,226,242,256)]], 'FORGE', n=6, nom='berceau')
    for a in (152,250): q = math.radians(a); boulon(2.75+1.47*math.cos(q), -.20, .10+1.47*math.sin(q), .042)
    av = set(bpy.data.objects); q = math.radians(204); A = Vector((2.75+1.60*math.cos(q),0,.10+1.60*math.sin(q)))
    # tout est construit a plat, vers -X, puis bascule autour de l'articulation
    tour([(-.25,.15),(-.23,.19),(.23,.19),(.25,.15)], M['FORGE'], (0,0,0), 'Y', 48, 'articulation'); tour([(.25,.11),(.28,.11),(.29,.09)], M['LAITON'], (0,0,0), 'Y', 6); vis(0,-.29,0,M['VIF'],M['VIDE'],.055)
    profil([(.02,.20),(-.12,.34),(-.26,.34),(-.26,-.34),(-.12,-.34),(.02,-.20)], .34, M['NOIR'], 'platine', bev=.03)
    for s in (1,-1):
        z = s*.195; tour([(-.76,.11),(-.75,.148),(-.68,.148),(-.66,.125),(-.36,.125),(-.34,.155),(-.25,.155)], M['SARCELLE'], (0,0,z), n=48, nom='verin'); tour([(-.83,.08),(-.82,.115),(-.76,.115),(-.76,.08)], M['LAITON'], (0,0,z), n=6)
        tige((-1.20,0,z),(-.76,0,z), .050, 'VIF'); pl.ressort_vrai((-1.17,0,z), (1,0,0), .104, .33, 5, .020, M['CUIVRE'])
        for k in range(8): a = 2*pi*k/8+.2; tige((-.37,.138*math.cos(a),z+.138*math.sin(a)),(-.315,.138*math.cos(a),z+.138*math.sin(a)), .015, 'VIF', 6)
    manometre(-.52, -.15, 0, .135, 1.1); tuyau([(-.71,-.13,.20),(-.74,-.24,.12),(-.66,-.24,.04),(-.58,-.16,.02)], .019, 'CUIVRE'); tuyau([(-.71,-.13,-.20),(-.74,-.24,-.12),(-.66,-.24,-.04),(-.58,-.16,-.02)], .019, 'CUIVRE')
    profil([(-1.16,.36),(-1.30,.38),(-1.36,.30),(-1.36,-.32),(-1.28,-.38),(-1.16,-.36)], .40, M['FORGE'], 'tete', bev=.035); [boulon(-1.26, -.20, z, .036) for z in (.25,-.25)]
    pontet(-1.16, -.33)
    c = lisse([(-1.30,.27),(-1.62,.27),(-2.00,.18),(-2.34,-.02),(-2.58,-.32),(-2.66,-.58),(-2.50,-.72),(-2.26,-.66),(-2.10,-.42),(-1.86,-.27),(-1.58,-.25),(-1.30,-.29)], 6); profil(c, .30, M['FORGE'], 'armature', bev=.035)
    m = [(-1.40,.0,.23),(-1.64,.01,.225),(-1.94,-.05,.20),(-2.20,-.20,.185),(-2.38,-.40,.165),(-2.44,-.50,.15)]; H = []; L = []
    for i, (x, z, h) in enumerate(m): a, b = m[max(0,i-1)], m[min(len(m)-1,i+1)]; t = Vector((b[0]-a[0],0,b[1]-a[1])).normalized(); n = Vector((t.z,0,-t.x)); H.append((x+n.x*h*.86,z+n.z*h*.86)); L.append((x-n.x*h*.86,z-n.z*h*.86))
    for s in (-1,1): profil(rond(H)+rond(L[::-1]), .13, M['BAKE'], 'plaquette', y=s*.185, bev=.05, seg=5)
    lacage([(-1.72,.0),(-1.92,-.045),(-2.12,-.15)], .275, .255, 9, .036); rosette(-1.50, 0, -.25, .042); rosette(-2.38, -.41, -.25, .042)
    profil(rond([(-2.70,-.46),(-2.76,-.64),(-2.58,-.82),(-2.30,-.80),(-2.16,-.66)])+rond([(-2.24,-.60),(-2.38,-.70),(-2.54,-.70),(-2.64,-.58),(-2.62,-.44)]), .36, M['LAITON'], 'calotte', bev=.03); cable([(-2.60,0,-.78),(-2.72,0,-.84),(-2.78,0,-.97),(-2.66,0,-1.03),(-2.56,0,-.94)], .026, M['VIF'], nom='anneau', cyc=True)
    R = Matrix.Translation(A) @ Matrix.Rotation(-math.radians(angle),4,'Y')
    for o in [o for o in bpy.data.objects if o not in av]: o.matrix_basis = R @ o.matrix_basis
    # anse de portage et bouchon arriere, dans les memes matieres
    P = [(1.95,1.32),(2.10,1.72),(2.50,1.90),(3.05,1.87),(3.45,1.64),(3.62,1.26)]; bras([(x,z,.05,.085) for x, z in P], 'FORGE', nom='anse'); lacage([(2.32,1.84),(2.72,1.92),(3.14,1.83)], .125, .095, 17, .032)
    for x, z in ((2.00,1.47),(3.56,1.41)): tour([(-.13,.10),(-.11,.13),(.11,.13),(.13,.10)], M['SARCELLE'], (x,0,z), 'Y', 40); vis(x,-.13,z,M['VIF'],M['VIDE'],.055)
    # deux barres de la coulee quittent la roue et viennent saisir la tete de la poignee
    h, g = R @ Vector((-1.24,0,.40)), R @ Vector((-.62,0,.52)); g0 = R @ Vector((-1.62,0,.30)); D = [(2.75+1.50*math.cos(a), .10+1.50*math.sin(a)) for a in [math.radians(k) for k in (112,128,144,160)]]+[(1.13,.02),(g.x,g.z),(h.x,h.z),(g0.x,g0.z)]
    for s in (-1,1): bras([(x,z,.060 if i < 7 else .030,.070) for i, (x, z) in enumerate(D)], 'GRIFFE', y=s*.150, n=8, nom='barre')
    for (x, z), w in ((D[1],.46),(D[3],.46)): boite((x,0,z), (.11,w,.15), M['NOIR'], .02, (0,math.atan2(-(z-.10),x-2.75),0), 'bride'); boulon(x, -w/2, z, .034)
    p = R @ Vector((-1.24,0,.38)); o = boite((p.x,0,p.z), (.15,.50,.17), M['NOIR'], .02, (0,-math.radians(angle),0), 'bride'); boulon(p.x, -.25, p.z, .038)
    profil([(4.30,-.72),(4.66,-.56),(5.24,-.46),(5.30,-.62),(5.10,-.76),(4.40,-.90)], .34, M['NOIR'], 'support', bev=.03); poignee_acier(4.56, -.76)
