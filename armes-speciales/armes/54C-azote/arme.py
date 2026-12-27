# 54C Azote, v2 : le Harpon (silhouette C validee). Anciennes versions : arme-v1.py, arme-v2-silhouettes.py
# Bouche +X, haut +Z, cote visible -Y, environ 7 unites de long.
# blender -b --factory-startup --python arme.py -- dossier largeur echantillons vues     vues : hero, tA..tD (tete), rA..rD (reservoirs et crosse), cA..cI (canon), bA..bE (corps), pA..pG (poignees), gA..gD (givre et camo)
import sys, os, time, traceback; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'commun'))
from textures import *
from textures import _ecrit, _face
from mathutils import noise
sys.path.append(os.path.join(os.path.dirname(os.path.dirname(ICI)), 'outils')); import plugins as pl
R90 = pi/2

# ---------- pieces propres a l'Azote
def orienter(o, p, d):
    o.location = p; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(d).normalized().to_track_quat('X','Z'); return o
def azote_mat():
    """Azote liquide qui bout : bleu profond, volutes claires."""
    g = G('azote liquide'); a = g.op('ADD', g.op('MULTIPLY', g.bruit(6.5, 12, .78, (1.5,1.5,.38)), .72), g.op('MULTIPLY', g.bruit(1.5, 3), .28)); c = degrade(g, a, [(.38,(.002,.020,.050)),(.50,(.006,.095,.20)),(.585,(.03,.30,.50)),(.70,(.42,.82,.96))])
    bu = g.op('MULTIPLY', g.rampe(cellules(g, 15), .20, .12), g.rampe(g.bruit(3.1, 4), .46, .60)); c = g.mel(bu, c, (.62,.92,1.))
    g.l(c, g.p.inputs['Base Color']); g.l(c, g.p.inputs['Emission Color']); g.p.inputs['Emission Strength'].default_value = 1.5; g.p.inputs['Roughness'].default_value = .2; return g.m
def neige_mat():
    """Givre epais des vannes d'azote : blanc mat, bleu dans les creux."""
    g = G('neige'); f = g.bruit(30, 10, .8); cr = g.rampe(g.creux(.18), .1, .6); c = g.mel(g.rampe(f, .35, .62), (.60,.76,.86), (.94,.98,1.)); c = g.mel(cr, c, (.10,.34,.55))
    g.l(c, g.p.inputs['Base Color']); g.p.inputs['Roughness'].default_value = .62; g.p.inputs['Emission Color'].default_value = (.35,.70,1.,1); g.p.inputs['Emission Strength'].default_value = .07; g.relief(g.op('ADD', g.op('MULTIPLY', f, .5), g.op('MULTIPLY', g.bruit(85, 6, .8), .5)), 1., .045); return g.m
def matieres_azote(x0, x1):
    """x0, x1 : debut du givre et givre plein, vers la bouche."""
    gv = (x0, x1)
    matieres_pro(ACIER=brosse('inox', (.26,.27,.28), .26, rouille=.3, givre=gv), NOIR=fonte('fonte', (.045,.050,.056), rouille=.45, givre=(x0+1.7,x1+2.6)), CERAM=craquele('porcelaine', (.66,.62,.52), givre=(x0+.8,x1+1.6)),
      SARCELLE=peinture('email sarcelle', (.012,.082,.095), (.36,.31,.22), usure=1.35, rouille=1., coul=.8, givre=(x0+1.4,x1+2.6)), CREME=peinture('email creme', (.55,.49,.35), rouille=.9, givre=(x0+.3,x1+1.2)))
    M['BOUCHE'] = fonte('acier de bouche', (.022,.025,.030), usure=1.2, rouille=.25, givre=(x0+.9,x1+2.0)); M['BOISV'] = bois_debout(); M['AZOTE'] = azote_mat(); M['NEIGE'] = neige_mat(); M['GLACE'] = glace('glace', force=.12)
    M['CROC'] = nickel('crocs', (.20,.21,.225), givre=(x0+1.6,x1+2.5), rouille=.6)
def bois_debout(col=(.085,.032,.013)):
    def b(g):
        v = onde(g, .9, 6, 4, 'X', (1.6,1.3,.20)); f = g.bruit(9,5,.7,(18,18,.9)); c = g.mel(g.rampe(v,.2,.8), x_(col,.45), x_(col,1.6)); c = g.mel(g.op('MULTIPLY', g.rampe(f,.54,.68),.7), c, x_(col,.18))
        return c, g.rampe(f,.3,.7,.3,.55), cst(g,0), g.op('MULTIPLY', g.op('SUBTRACT', 1., g.rampe(f,.52,.7)), .5)
    return usee('noyer debout', b, nu=(.24,.13,.065), rouille=0, coul=.35, coat=.45, force=.35, dist=.014)
def bouteille(p, d, L, r, mat='SARCELLE', bande=None, robinet=True):
    """Vraie bouteille de gaz : cul arrondi, epaules rondes, col et robinet laiton. p = cul, d = vers le col."""
    d = Vector(d).normalized(); p = Vector(p); h = r*1.15; b = r*.30; n = r*.34
    q = [(b-b*math.cos(a), r*.62+(r*.38)*math.sin(a)) for a in [R90*k/6 for k in range(7)]]+[(L-h+h*math.sin(a), n+(r-n)*math.cos(a)) for a in [R90*k/12 for k in range(13)]]
    orienter(tour(q, M[mat], n=64, nom='bouteille'), p, d)
    if bande: orienter(tour([(L-h-.26,r+.004),(L-h-.14,r+.004)], M[bande], n=64, nom='bande'), p, d)
    orienter(tour([(L-.03,n*1.25),(L+.05,n*1.25),(L+.06,n*.9),(L+.12,n*.9)], M['LAITON'], n=32, nom='col'), p, d)
    if robinet: orienter(tour([(L+.10,n*1.35),(L+.30,n*1.35),(L+.34,n*.9)], M['LAITON'], n=6, nom='robinet'), p, d)
    return p+d*(L+.32)
def bouteille_verre(p, d, L, r, cage=8):
    """Reservoir en verre sous cage d'acier : l'azote bout dedans et sert de jauge."""
    d = Vector(d).normalized(); p = Vector(p); f = lambda k, a, b: [(a+(.12*k)*(1-math.cos(t)), r*k*(.55+.45*math.sin(t))) for t in [R90*j/6 for j in range(7)]]+[(b-(.12*k)*(1-math.cos(t)), r*k*(.55+.45*math.sin(t))) for t in [R90-R90*j/6 for j in range(7)]]
    orienter(tour(f(1,.10,L-.10), M['VERRE'], n=64, nom='verre'), p, d); orienter(tour(f(.90,.14,L-.14), M['AZOTE'], n=64, nom='azote'), p, d)
    for a, b in ((0,.18),(L-.18,L)): orienter(tour([(a,r*.8),(a+.02,r*1.08),(b-.02,r*1.08),(b,r*.95)], M['LAITON'], n=48, nom='culot'), p, d)
    q = d.to_track_quat('X','Z')
    for k in range(cage): t = 2*pi*k/cage+.2; orienter(tour([(.05,.017),(L-.05,.017)], M['NOIR'], n=12, nom='barreau'), p+q@Vector((0,r*1.10*math.cos(t),r*1.10*math.sin(t))), d)
    for a in (.36,.66): orienter(tore(r*1.10, .020, M['NOIR'], (0,0,0)), p+d*(L*a), d)
def isol(x0, x1, r, R, n, z=0, y=0, petit=.62, mat='CERAM', Rb=None):
    """Traversee haute tension : jupes fines couchees vers l'arriere, une grande une petite."""
    P = (x1-x0)/n; q = [(x0,r)]
    for i in range(n):
        Ri = R+((Rb or R)-R)*i/max(1,n-1); H = (Ri if i%2==0 else r+(Ri-r)*petit)-r; a = x0+i*P
        q += [(a+.16*P,r),(a+.20*P,r+.10*H),(a+.13*P,r+.60*H),(a+.06*P,r+.94*H),(a+.09*P,r+H),(a+.17*P,r+.985*H),(a+.38*P,r+.62*H),(a+.66*P,r+.22*H),(a+.90*P,r)]
    return tour(q+[(x1,r)], M[mat], (0,y,z), n=72, nom='isolateur')
def tirants(x0, x1, R, n, z=0, e=.032, a0=.5):
    for k in range(n):
        t = 2*pi*k/n+a0; p = (0,R*math.cos(t),z+R*math.sin(t)); tour([(x0,e),(x1,e)], M['ACIER'], p, n=16, nom='tirant')
        for x in (x0,x1-.07): tour([(x,e*2),(x+.07,e*2)], M['LAITON'], p, n=6, nom='ecrou')
def griffes(x, r, L, h, n, z=0, e=.12, a0=R90, pince=.0, mat='CROC'):
    """Crocs courbes en couronne : ils s'ouvrent puis se referment vers le jet."""
    for k in range(n):
        o = lame(lisse([(-.10*L,-.02),(.02*L,h*.34),(.22*L,h*.86),(.45*L,h),(.70*L,h*.78),(.90*L,h*.30-pince*.6),(L,-h*.12-pince),(.80*L,h*.10-pince*.4),(.58*L,h*.42),(.38*L,h*.46),(.20*L,h*.20),(.10*L,-.06)],3), e, mat=mat)
        o.matrix_world = Matrix.Translation((x,0,z))@Matrix.Rotation(-R90+a0+2*pi*k/n, 4, 'X')@Matrix.Translation((0,0,r))
def bouche(x0, r0, x1, r1, z=0, trous=10, mat='BOUCHE'):
    """Buse evasee, fond perce de trous comme les lance-flammes, coeur lumineux."""
    pavillon([(x0,r0),(x0+(x1-x0)*.35,r0*1.05),(x0+(x1-x0)*.75,r0+(r1-r0)*.6),(x1,r1)], (r1-r0)*.25+.05, mat, z); tour([(x1-.10,r1-.02),(x1-.08,r1+.045),(x1+.01,r1+.045),(x1+.03,r1),(x1+.01,r1-.07),(x1-.10,r1-.07)], M['ACIER'], (0,0,z), ferme=True, n=72, nom='levre')
    xf = x1-.16; rf = r1-.07; disque(xf-.06, rf, M['NOIR'], z=z, e=.06); tour([(xf-.02,rf*.30),(xf+.05,rf*.27),(xf+.08,rf*.16)], M['LAITON'], (0,0,z), n=6)
    for k in range(trous):
        t = 2*pi*k/trous; disque(xf-.01, rf*.17, M['VIDE'], rf*.66*math.cos(t), z+rf*.66*math.sin(t), .016); disque(xf-.005, rf*.10, M['AZOTE'], rf*.66*math.cos(t), z+rf*.66*math.sin(t), .016)
def rime(x0, x1, r, amp, z=0, y=0, g=0):
    """Manchon de neige gelee autour d'un tube."""
    bm = bmesh.new(); nx, na = max(16,int((x1-x0)/.010)), 128; A = []
    for i in range(nx+1):
        u = i/nx; bord = min(1, min(u,1-u)*(x1-x0)/.14)**.5; x = x0+(x1-x0)*u; an = []
        for k in range(na):
            t = 2*pi*k/na; c, s = math.cos(t), math.sin(t); v = Vector((x*5+g, c*r*6.5, s*r*6.5)); b = noise.fractal(v, .8, 2.1, 5)*.42+.34+abs(noise.fractal(v*4.5, .7, 2.2, 5))*.75; R = r*.94+bord*amp*(max(0,b)+.12)*(1.25 if s < -.2 else 1)
            an.append(bm.verts.new((x, y+R*c, z+R*s)))
        A.append(an)
    for a, b in zip(A, A[1:]):
        for k in range(na): bm.faces.new((a[k],a[(k+1)%na],b[(k+1)%na],b[k]))
    bm.faces.new(A[0]); bm.faces.new(A[-1]); o = depuis_bm(bm, 'rime', M['NEIGE'])
    for p in o.data.polygons: p.use_smooth = True
    return o
def glacons(x0, x1, n, r, z=0, y=0, L=(.08,.38)):
    """Glacons accroches sous un volume rond de rayon r : ils partent de la surface, par grappes."""
    c = [random.uniform(x0,x1) for _ in range(max(2,n//4))]
    for k in range(n):
        x = min(x1, max(x0, random.choice(c)+random.gauss(0,.10))); dy = random.uniform(-.45,.35)*r; h = L[0]+(L[1]-L[0])*random.random()**2.2; b = .020+h*.085; zz = z-math.sqrt(max(0,r*r-dy*dy))+.04
        q = [(0,b*1.5),(.05,b),(h*.35,b*.72),(h*.5,b*.66),(h*.75,b*.36),(h,.002)]; tour(q, M['GLACE'], (x,y+dy,zz), n=14, nom='glacon').rotation_euler = (random.uniform(-.04,.04), R90+random.uniform(-.07,.07), 0)
def poignee_avant(x, z, h=.95, rot=.12):
    o = tour(courbe([(0,.12),(-.05,.15),(-.25,.14),(-.5,.17),(-h+.12,.15),(-h,.10)],5), M['BOISV'], (x,0,z), 'Z', nom='poignee avant'); o.rotation_euler = (0,-R90+rot,0)
    o = tour([(.06,.17),(-.06,.17)], M['LAITON'], (x,0,z), 'Z'); o.rotation_euler = (0,-R90+rot,0)
def cristal(p, L, r, n=6):
    bm = bmesh.new(); A = [[bm.verts.new((x*L, k*r*math.cos(2*pi*j/n+x)*random.uniform(.85,1.1), k*r*math.sin(2*pi*j/n+x)*random.uniform(.85,1.1))) for j in range(n)] for x, k in ((0,.35),(.22,1),(.62,.86))]; f = bm.verts.new((L,0,.02))
    for a, b in zip(A, A[1:]):
        for j in range(n): bm.faces.new((a[j],a[(j+1)%n],b[(j+1)%n],b[j]))
    for j in range(n): bm.faces.new((A[-1][j],A[-1][(j+1)%n],f))
    bm.faces.new(A[0]); o = depuis_bm(bm, 'cristal', M['GLACE'], .012, 2); o.location = p
    for q in o.data.polygons: q.use_smooth = False
    return o
def sangle(x, cs, r, l=.12, mat='NOIR', ep=.035):
    """Feuillard d'acier qui ceinture un groupe de tubes. cs = centres (y,z)."""
    pts = [(c[0]+((c[2]+.01 if len(c) > 2 else r)+.02)*math.cos(t), c[1]+((c[2]+.01 if len(c) > 2 else r)+.02)*math.sin(t)) for c in cs for t in [2*pi*k/40 for k in range(40)]]; pts = sorted(set(pts)); cr = lambda o,a,b: (a[0]-o[0])*(b[1]-o[1])-(a[1]-o[1])*(b[0]-o[0])
    def demi(P):
        h = []
        for p in P:
            while len(h) > 1 and cr(h[-2],h[-1],p) <= 0: h.pop()
            h.append(p)
        return h[:-1]
    h = demi(pts)+demi(pts[::-1]); bm = bmesh.new(); m = Vector((sum(p[0] for p in h)/len(h), sum(p[1] for p in h)/len(h))); an = []
    for dx, e in ((-l/2,0),(-l/2,ep),(l/2,ep),(l/2,0)): an.append([bm.verts.new((x+dx, *(Vector(p)+(Vector(p)-m).normalized()*e))) for p in h])
    for i in range(4):
        a, b = an[i], an[(i+1)%4]
        for k in range(len(h)): bm.faces.new((a[k],a[(k+1)%len(h)],b[(k+1)%len(h)],b[k]))
    depuis_bm(bm, 'sangle', M[mat], .008, 2)

# ---------- le Harpon (silhouette C validee), partie par partie
def cristal_mat():
    """Glace claire, bulles et veines bleues lumineuses (esprit camo de glace)."""
    g = G('cristal'); b = g.bruit(5, 10, .7); v = g.rampe(cellules(g, 3.6, True), 0, .035); f = g.bruit(1.8, 4, .6)
    g.l(g.mel(g.rampe(b, .42, .66), (.42,.74,.92), (.95,.98,1.)), g.p.inputs['Base Color']); g.l(g.rampe(b, .4, .7, .03, .42), g.p.inputs['Roughness']); g.p.inputs['IOR'].default_value = 1.25
    g.l(g.rampe(b, .46, .72, .92, .25), g.p.inputs['Transmission Weight']); g.p.inputs['Emission Color'].default_value = (.06,.50,1.,1)
    g.l(g.op('ADD', g.op('MULTIPLY', g.op('SUBTRACT', 1., v), g.rampe(f, .4, .6, .1, .9)), .05), g.p.inputs['Emission Strength']); g.relief(b, .35, .02); return g.m
def interp(L, u):
    k = u*(len(L)-1); i = min(int(k), len(L)-2); return L[i]+(L[i+1]-L[i])*(k-i)
SEC = [(-1,0),(-.60,.62),(0,1),(.60,.62),(1,0),(.55,-.60),(0,-.72),(-.55,-.60)]
def croc(pts, W, E, mat='CROC', sec=SEC, n=7):
    """Croc forge : trace (x, rayon), largeur W et epaisseur E le long, arete vive sur le dos."""
    q = courbe([(x,0,z) for x, z in pts], n); bm = bmesh.new(); A = []
    for i, p in enumerate(q):
        a, b = Vector(q[max(0,i-1)]), Vector(q[min(len(q)-1,i+1)]); t = (b-a).normalized(); N = Vector((-t.z,0,t.x)); u = i/(len(q)-1); w, e = interp(W,u), interp(E,u)
        A.append([bm.verts.new(Vector(p)+Vector((0,w*s,0))+N*(e*h)) for s, h in sec])
    m = len(sec)
    for a, b in zip(A, A[1:]):
        for k in range(m): bm.faces.new((a[k],a[(k+1)%m],b[(k+1)%m],b[k]))
    bm.faces.new(A[0]); bm.faces.new(A[-1]); return depuis_bm(bm, 'croc', M[mat], .006, 2)
def couronne(fn, n, x, z, a0=0):
    """Repete fn() n fois autour de l'axe du canon ; fn dessine vers le haut, x=0 a la base."""
    for k in range(n):
        av = set(bpy.context.scene.objects); fn(k)
        for o in set(bpy.context.scene.objects)-av: o.matrix_world = Matrix.Translation((x,0,z))@Matrix.Rotation(-(a0+2*pi*k/n), 4, 'X')@o.matrix_basis
def eclat(p, d, L, r, coeur=True, n=6):
    """Cristal de glace taille, coeur lumineux."""
    bm = bmesh.new(); tw = random.random()*6; q = [random.uniform(.72,1.15) for _ in range(n)]
    A = [[bm.verts.new((x*L+(0 if x<.5 else random.uniform(-.07,.07)*L), k*r*q[j]*math.cos(2*pi*j/n+tw), k*r*q[j]*math.sin(2*pi*j/n+tw))) for j in range(n)] for x, k in ((0,.55),(.30,1),(.66,.84))]; f = bm.verts.new((L,random.uniform(-.2,.2)*r,random.uniform(-.2,.2)*r))
    for a, b in zip(A, A[1:]):
        for j in range(n): bm.faces.new((a[j],a[(j+1)%n],b[(j+1)%n],b[j]))
    for j in range(n): bm.faces.new((A[-1][j],A[-1][(j+1)%n],f))
    bm.faces.new(A[0]); o = depuis_bm(bm, 'eclat', M['CRISTAL'], .006, 1)
    for pg in o.data.polygons: pg.use_smooth = False
    orienter(o, p, d)
    if coeur: orienter(tour([(.05*L,.10*r),(.30*L,.34*r),(.62*L,.22*r),(.86*L,.01*r)], M['AZOTE'], n=8, nom='coeur'), p, d)
def axe_y(x, z, r, l, mat='LAITON', n=24): tour([(-l/2,r*.8),(-l/2+.015,r),(l/2-.015,r),(l/2,r*.8)], M[mat], (x,0,z), 'Y', n=n)
def ajutages(x, R, n, z, a0=0, L=.30):
    for k in range(n): t = 2*pi*k/n+a0; p = (0,R*math.cos(t),z+R*math.sin(t)); tour([(x,.075),(x+.08,.075),(x+.09,.055),(x+L-.05,.045),(x+L,.030)], M['LAITON'], p, n=20); disque(x+L, .020, M['VIDE'], p[1], p[2], .004)

def tete_A(z):
    """LES SERRES : quatre crocs articules, verins, gros cristal serti."""
    tour([(6.02,.19),(6.08,.34),(6.16,.38),(6.36,.38),(6.44,.32),(6.46,.24)], M['NOIR'], (0,0,z), n=64); tore(.385,.026,M['LAITON'],(6.26,0,z))
    def serre(k):
        boite((.02,0,.40),(.24,.30,.16),M['NOIR'],.025); axe_y(.05,.46,.075,.38); axe_y(.05,.46,.040,.42,'VIF',6)
        croc([(.0,.45),(.30,.66),(.72,.76),(1.16,.60),(1.50,.27),(1.70,.02)],[.105,.135,.125,.095,.055,.004],[.085,.10,.09,.075,.05,.004])
        a, b = Vector((-.12,0,.62)), Vector((.50,0,.86)); d = b-a; orienter(tour([(0,.045),(d.length*.55,.045),(d.length*.57,.036)], M['LAITON'], n=20), a, d); orienter(tour([(d.length*.5,.020),(d.length,.020)], M['VIF'], n=16), a, d); axe_y(-.10,.62,.05,.16,'NOIR'); axe_y(.50,.85,.045,.15,'NOIR'); boite((-.10,0,.50),(.10,.12,.22),M['NOIR'],.015)
    couronne(serre, 4, 6.24, z, pi/4+.10); tour([(6.42,.25),(6.50,.29),(6.62,.27),(6.64,.20)], M['LAITON'], (0,0,z), n=8); eclat((6.46,0,z),(1,0,0),1.22,.235)
    ajutages(6.40,.31,4,z,.12,.34)
def tete_B(z):
    """LA BALEINIERE : trois fers de harpon a barbes, ligatures, longue pointe de glace."""
    tour([(6.02,.19),(6.06,.29),(6.40,.33),(6.46,.33),(6.50,.26)], M['NOIR'], (0,0,z), n=64)
    def fer(k):
        c = lisse([(-.16,.19),(.35,.20),(.90,.17),(1.40,.17),(1.98,.23)],1)
        haut = [(1.98,.215),(1.74,.36),(1.52,.45),(1.30,.55),(1.12,.70),(1.16,.52),(1.10,.42),(.92,.38),(.74,.42),(.58,.52),(.44,.70),(.44,.50),(.36,.40),(.18,.36),(-.16,.35)]; bas = [(-.16,.19),(.35,.21),(.90,.19),(1.40,.155),(1.72,.16)]
        lame(bas+haut, .11, mat='LAME'); axe_y(.02,.27,.055,.19); axe_y(.74,.30,.050,.17); boite((-.02,0,.27),(.22,.20,.20),M['NOIR'],.02)
    couronne(fer, 3, 6.36, z, .22); ligature(6.39,.372,0,z,11,.013,'CUIVRE',1.95); tour([(6.92,.155),(6.94,.20),(7.02,.20),(7.04,.155)], M['LAITON'], (0,0,z), n=6); eclat((6.40,0,z),(1,0,0),1.42,.145); ajutages(6.44,.24,3,z,.22+R90+pi/3,.36)
def tete_C(z):
    """LA FLEUR : petales d'acier tranchants, ampoule d'azote au coeur, buse au bout."""
    tour([(6.02,.19),(6.08,.36),(6.20,.40),(6.34,.40),(6.42,.34)], M['NOIR'], (0,0,z), n=64); tore(.40,.028,M['LAITON'],(6.27,0,z))
    sec = [(-1,-.55),(-.55,.35),(0,1),(.55,.35),(1,-.55),(.5,-.65),(0,-.1),(-.5,-.65)]
    couronne(lambda k: croc([(-.05,.33),(.28,.47),(.62,.52),(.92,.60),(1.16,.84)],[.12,.165,.15,.09,.004],[.035,.04,.04,.03,.004],'SARCELLE',sec), 7, 6.24, z, pi/7)
    couronne(lambda k: (croc([(-.05,.36),(.35,.56),(.80,.60),(1.22,.66),(1.60,.92)],[.13,.195,.18,.11,.004],[.05,.055,.055,.04,.004],'CROC',sec), axe_y(.0,.41,.035,.20)), 7, 6.24, z, 0)
    sphere(.30, (6.72,0,z), M['VERRE'], (1.25,1,1)); sphere(.262, (6.72,0,z), M['AZOTE'], (1.25,1,1)); [tore(.31,.014,M['LAITON'],(6.72,0,z),(0,0,R90+a*pi/3)) for a in range(3)]
    tour([(7.04,.10),(7.08,.15),(7.20,.15),(7.24,.12),(7.42,.10),(7.44,.07)], M['LAITON'], (0,0,z), n=32); disque(7.43,.068,M['VIDE'],z=z); [tour([(7.30,.022),(7.445,.018)], M['VIF'], (0,.10*math.cos(t),z+.10*math.sin(t)), n=10) for t in [2*pi*k/6 for k in range(6)]]
def tete_D(z):
    """LE GEL : bouche noire fendue, la glace a pousse a travers le metal."""
    bouche(6.02,.26,6.92,.46,z,9); [tour([(x-.05,r),(x-.05,r+.04),(x+.05,r+.04),(x+.05,r)], M['NOIR'], (0,0,z), ferme=True, n=64) for x, r in ((6.20,.27),(6.52,.32))]
    st = random.getstate(); random.seed(77)
    for k in range(13):
        t = 2*pi*k/13+random.uniform(-.16,.16); gr = k%3 == 0; o = random.uniform(.16,.34) if gr else random.uniform(.35,.80); x = random.uniform(6.28,6.45) if gr else random.uniform(6.12,6.62); R = .30
        eclat((x,R*math.cos(t),z+R*math.sin(t)),(1,o*math.cos(t),o*math.sin(t)),random.uniform(1.25,1.60) if gr else random.uniform(.45,.90),random.uniform(.115,.15) if gr else random.uniform(.06,.10),True,random.choice((5,6)))
    random.setstate(st); rime(6.05,6.62,.31,.10,z,0,3); couronne(lambda k: croc([(-.05,.36),(.30,.50),(.75,.58),(1.10,.50),(1.36,.34)],[.06,.075,.07,.05,.004],[.05,.055,.05,.04,.004]), 3, 6.20, z, .95)
TETES = dict(A=tete_A, B=tete_B, C=tete_C, D=tete_D)

def patin(z0, z1, l, x=.14, mat='GOMME'):
    profil([(x+.08,z1-.04),(x+.28,z1),(x+.36,z1-.10),(x+.36,z0+.10),(x+.24,z0),(x+.06,z0+.04),(x,z0+.40),(x,z1-.35)], l, M[mat], 'patin', bev=.07)
    for k in range(6): boite((x+.02,0,z0+.42+k*(z1-z0-.80)/5),(.05,l*.86,.028),M['VIDE'],.006)
def boucle(x, y, z, l=.12):
    for dx in (-1,1): boite((x+dx*l*.62,y-.02,z),(.022,.03,.19),M['LAITON'],.008)
    for dz in (-1,1): boite((x,y-.02,z+dz*.085),(l*1.4,.03,.022),M['LAITON'],.008)
    boite((x,y-.035,z-.01),(.018,.02,.17),M['LAITON'],.006)
def res_A(z):
    'LE FAISCEAU : deux bouteilles acier, une en verre, berceau en fer et ceintures de cuir.'
    cs = [(-.27,-.12),(.27,-.12),(0,.35)]
    bouteille((.46,-.27,-.12),(1,0,0),1.91,.265,'SARCELLE','DANGER'); bouteille((.46,.27,-.12),(1,0,0),1.91,.265,'SARCELLE'); bouteille_verre((.46,0,.35),(1,0,0),2.03,.255,7)
    for x in (.80,1.72): sangle(x, cs, .27, .15, 'CUIR', .03); boucle(x, -.555, -.02, .15)
    for y in (-.24,.24): tour([(.40,.035),(2.36,.035)], M['NOIR'], (0,y,-.44), n=16)
    for x in (.62,1.28,1.98): boite((x,0,-.44),(.09,.60,.07),M['NOIR'],.015)
    _ecrit('N2  -196 °C', (1.26,-.535,-.13), .125, M['PAPIER'], prof=.006); patin(-.66, .72, .74); volant(2.60,-.44,-.12,.13); attache(.62,-.50)
def res_B(z):
    'LE TAMBOUR : trois ampoules d azote qui tournent dans une cage, comme un barillet.'
    c = .06; R = .29
    for k in range(3): t = 2*pi*k/3+pi+.35; bouteille_verre((.56,R*math.cos(t),c+R*math.sin(t)),(1,0,0),1.62,.232,0)
    tour([(.40,.40),(.44,.57),(.60,.57),(.64,.50)], M['NOIR'], (0,0,c), n=72); tour([(2.10,.50),(2.13,.57),(2.26,.57),(2.34,.44)], M['NOIR'], (0,0,c), n=72); tour([(.5,.05),(2.3,.05)], M['VIF'], (0,0,c))
    for k in range(24): t = 2*pi*k/24; boite((2.195,.58*math.cos(t),c+.58*math.sin(t)),(.11,.05,.07),M['ACIER'],.01,(t,0,0))
    for k in range(6): t = 2*pi*k/6+.28; boite((1.36,.555*math.cos(t),c+.555*math.sin(t)),(1.52,.035,.075),M['ACIER'],.01,(t,0,0))
    for x in (.98,1.74): tour([(x-.035,.565),(x-.035,.60),(x+.035,.60),(x+.035,.565)], M['LAITON'], (0,0,c), ferme=True, n=72)
    cable([(2.19,-.46,.42),(2.20,-.62,.58),(2.12,-.72,.74)], .03, M['VIF']); sphere(.06,(2.11,-.73,.76),M['BAKE']); patin(-.62, .70, .62, .10); tour([(.30,.22),(.46,.22)], M['ACIER'], (0,0,c))
def res_C(z):
    'L AMPOULE : un enorme vase en verre serre dans un serpentin de cuivre, deux petites bouteilles dessous.'
    c = .20; bouteille_verre((.48,0,c),(1,0,0),1.86,.40,0); ressort((.76,0,c),(2.10,0,c),.435,.026,6,'CUIVRE'); tour([(.44,.30),(.50,.45),(.66,.45),(.70,.42)], M['NOIR'], (0,0,c), n=64); tour([(2.12,.42),(2.16,.46),(2.32,.46),(2.40,.36)], M['NOIR'], (0,0,c), n=64)
    for k in range(4): t = R90*k+pi/4; tour([(.60,.028),(2.24,.028)], M['ACIER'], (0,.485*math.cos(t),c+.485*math.sin(t)), n=16); [tour([(x,.052),(x+.05,.052)], M['LAITON'], (0,.485*math.cos(t),c+.485*math.sin(t)), n=6) for x in (.58,2.22)]
    bouteille((.52,-.21,-.40),(1,0,0),1.55,.185,'SARCELLE','DANGER'); bouteille((.52,.21,-.40),(1,0,0),1.55,.185,'SARCELLE')
    for x in (.80,1.62): sangle(x, [(-.21,-.40,.185),(.21,-.40,.185)], .19, .10); [boite((x,s*.30,-.16),(.10,.05,.34),M['NOIR'],.012,(s*.25,0,0)) for s in (-1,1)]
    tuyau([(2.36,-.21,-.40),(2.52,-.30,-.36),(2.56,-.34,-.16),(2.50,-.28,.06)], .035); patin(-.66, .74, .72)
def res_D(z):
    'LA CROSSE : vraie crosse en noyer facon MAS, les trois bouteilles sanglees dessus au cuir.'
    profil(lisse([(2.36,.06),(2.36,-.38),(1.75,-.45),(1.05,-.66),(.34,-.92),(.17,-.88),(.12,-.50),(.17,-.06),(.60,-.02),(1.6,.04)],6), .42, M['BOIS'], 'crosse', bev=.12, seg=6); plaque_couche(.12, -.93, .00, .46)
    bouteille((.42,-.26,.12),(1,0,0),1.72,.205,'SARCELLE','DANGER'); bouteille((.42,.26,.12),(1,0,0),1.72,.205,'SARCELLE'); bouteille_verre((.40,0,.42),(1,0,0),1.98,.235,7)
    for x, b in ((.78,-.72),(1.66,-.44)): sangle(x, [(-.26,.12,.205),(.26,.12,.205),(0,.42,.235),(-.16,b+.04,.05),(.16,b+.04,.05)], .2, .13, 'CUIR', .028); boucle(x, -.44, -.14, .13)
    for x in (1.95,2.20): _face(tour([(0,.055),(.02,.05),(.035,.02)], M['LAITON'], (x,-.215,-.22), n=24), -1)
    _ecrit('54', (.52,-.216,-.46), .22, M['VIDE'], prof=.002); attache(1.25,-.62); boite((.44,0,.26),(.10,.60,.09),M['NOIR'],.02)
RESERVOIRS = dict(A=res_A, B=res_B, C=res_C, D=res_D)

def brun_mat(gv):
    def b(g): n = g.bruit(2.2,7,.7); return g.mel(g.rampe(n,.35,.68), (.055,.016,.008), (.20,.062,.022)), cst(g,.10), cst(g,0), g.op('MULTIPLY', g.bruit(7,3), .4)
    return usee('email brun', b, nu=(.52,.44,.34), usure=.8, rouille=0, coul=.2, coat=1, force=.12, givre=gv)
def bague(x0, x1, r, z, mat='NOIR', n=64, bd=.03): return tour([(x0,r-bd*2),(x0+bd,r),(x1-bd,r),(x1,r-bd*2)], M[mat], (0,0,z), n=n)
def casse(o, p, r):
    'Eclat manquant : morceau arrache dans la porcelaine.'
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r)
    for v in bm.verts: v.co *= random.uniform(.72,1.22)
    c = depuis_bm(bm, 'casse', None); c.location = p; c.hide_render = True; m = o.modifiers.new('casse','BOOLEAN'); m.object = c; m.operation = 'DIFFERENCE'; m.solver = 'EXACT'
def can_A(z):
    'LA COLONNE : une seule longue porcelaine effilee, jupes fines, tirants d acier, deux jupes cassees.'
    bague(3.54,3.84,.36,z); o = isol(3.80,5.72,.155,.41,13,z,0,.60,'CERAM',.27); casse(o,(4.33,-.36,z+.10),.15); casse(o,(5.02,-.30,z-.12),.12)
    for k in range(3): t = 2*pi*k/3+R90+.0; p = (0,.43*math.cos(t),z+.43*math.sin(t)); cable([(3.62,p[1]*.72,z+(p[2]-z)*.72),(3.80,p[1],p[2]),(4.7,p[1]*.86,z+(p[2]-z)*.86),(5.78,p[1]*.66,z+(p[2]-z)*.66)], .022, M['ACIER'])
    bague(5.66,5.84,.30,z); tour([(5.70,.30),(5.72,.325),(5.78,.325),(5.80,.30)], M['LAITON'], (0,0,z), n=64); tour([(5.8,.15),(6.1,.15)], M['ACIER'], (0,0,z)); rime(5.83,6.05,.155,.05,z)
def can_B(z):
    'LE TRANSFO : deux traversees en email brun, brides en fonte boulonnees, ruban de cuivre.'
    bague(3.54,3.80,.36,z); isol(3.78,4.66,.20,.39,6,z,0,.66,'BRUN'); bague(4.64,4.90,.36,z); isol(4.88,5.70,.17,.33,6,z,0,.66,'BRUN',.28); bague(5.68,5.86,.29,z)
    for x, R, n in ((3.67,.36,8),(4.77,.36,8)):
        for k in range(n): t = 2*pi*k/n+.2; o = orienter(tour([(-.02,.040),(.03,.040),(.04,.032)], M['LAITON'], n=6), (x,(R-.01)*math.cos(t),z+(R-.01)*math.sin(t)), (0,math.cos(t),math.sin(t)))
    cable([(4.70,-.30,z+.22),(4.62,-.44,z+.20),(4.20,-.45,z+.16),(3.78,-.44,z+.14),(3.70,-.33,z+.12)], .026, M['CUIVRE']); tour([(5.84,.15),(6.1,.15)], M['ACIER'], (0,0,z)); rime(5.85,6.05,.155,.05,z)
    boite((4.77,-.355,z-.02),(.21,.03,.17),M['LAITON'],.008); _ecrit('15 kV', (4.77,-.373,z-.02), .075, M['VIDE'])
def can_C(z):
    'LE SERPENTIN : tube gele etrangle par un serpentin de cuivre, tenu par trois disques de porcelaine.'
    bague(3.54,3.80,.34,z); tour([(3.7,.135),(6.1,.135)], M['ACIER'], (0,0,z)); rime(3.80,5.98,.150,.055,z,0,2)
    def disq(x, R): tour([(x-.10,.16),(x-.07,.20),(x-.05,R*.9),(x-.03,R),(x+.02,R),(x+.045,R*.92),(x+.06,.22),(x+.10,.17)], M['CERAM'], (0,0,z), n=72); tour([(x-.115,.20),(x+.115,.20)], M['LAITON'], (0,0,z), n=8)
    [disq(x,R) for x, R in ((3.98,.38),(4.86,.36),(5.72,.32))]
    for a, b in ((4.12,4.72),(5.00,5.58)): ressort((a,0,z),(b,0,z),.262,.034,6,'CUIVRE')
    for k in range(3): t = 2*pi*k/3+.4; tour([(3.75,.022),(5.85,.022)], M['VIF'], (0,.30*math.cos(t),z+.30*math.sin(t)), n=12)
    bague(5.82,5.98,.27,z)
def can_D(z):
    'LA CULASSE : fourreau d acier a pans, fendu, l azote brille dans les fentes.'
    bague(3.54,3.80,.36,z); isol(3.78,4.10,.20,.37,2,z,0,.8); tour([(4.05,.185),(5.95,.185)], M['AZOTE'], (0,0,z), n=48)
    for x0, x1 in ((4.10,4.70),(4.80,5.40),(5.50,5.92)):
        for k in range(8): t = 2*pi*k/8+pi/8; boite(((x0+x1)/2,.258*math.cos(t),z+.258*math.sin(t)),(x1-x0,.055,.145),M['CANON'],.014,(t,0,0),'pan')
    for x in (4.08,4.75,5.45,5.93):
        tour([(x-.07,.27),(x-.05,.325),(x+.05,.325),(x+.07,.27)], M['NOIR'], (0,0,z), n=8)
        for k in range(8): t = 2*pi*k/8+pi/8; orienter(tour([(-.02,.024),(.018,.024),(.026,.016)], M['LAITON'], n=6), (x,.300*math.cos(t),z+.300*math.sin(t)), (0,math.cos(t),math.sin(t)))
    guidon(5.45,z+.30)
def serpentin(z, niveau):
    'Le Serpentin cryogenique. 1 : givre et glacons ; 2 : la neige avale les spires ; 3 : la glace eclate a travers.'
    gx = {1:(3.2,7.4,.85), 2:(2.8,6.6,.95), 3:(3.4,7.8,.75), 4:(3.2,7.4,.85), 5:(3.2,7.4,.85)}[niveau]
    cu = patine('cuivre gele', (.46,.15,.068), .5, nu=(.86,.44,.26), givre=gx); po = craquele('porcelaine gelee', (.66,.62,.52), givre=(3.0,8.2,.9)); fe = fonte('fonte gelee', (.045,.050,.056), rouille=.35, givre=(2.6,8.4,.8))
    st = random.getstate(); random.seed(540+niveau)
    def disq(x, R):
        tour([(x-.10,.18),(x-.07,.21),(x-.05,R*.9),(x-.03,R),(x+.02,R),(x+.045,R*.92),(x+.06,.23),(x+.10,.18)], po, (0,0,z), n=72); tour([(x-.115,.21),(x+.115,.21)], M['LAITON'], (0,0,z), n=8)
    tour([(3.54,.28),(3.57,.34),(3.77,.34),(3.80,.28)], fe, (0,0,z), n=64); tour([(5.82,.22),(5.85,.28),(5.96,.28),(5.99,.22)], fe, (0,0,z), n=64)
    tour([(3.75,.185),(5.9,.185)], M['VERRE'], (0,0,z), n=48); tour([(3.75,.160),(5.9,.160)], M['AZOTE'], (0,0,z), n=48)
    [disq(x,R) for x, R in ((3.98,.39),(4.86,.37),(5.72,.33))]
    for a, b in ((4.13,4.71),(5.01,5.57)): ressort((a,0,z),(b,0,z),.265,.036,6,'CUIVRE').data.materials[0] = cu
    for k in range(3): t = 2*pi*k/3+.4; tour([(3.75,.022),(5.85,.022)], fe, (0,.315*math.cos(t),z+.315*math.sin(t)), n=12)
    glacons(4.12,4.72,12+4*min(niveau,3),.29,z,0,(.08,.42)); glacons(5.00,5.62,14+4*min(niveau,3),.29,z,0,(.10,.55)); glacons(3.94,4.02,4,.39,z,0,(.06,.22)); glacons(4.82,4.90,5,.37,z,0,(.06,.26)); glacons(5.68,5.76,5,.33,z,0,(.08,.34))
    if niveau in (1,4,5): rime(4.62,4.82,.20,.09,z,0,1); rime(5.46,5.68,.21,.09,z,0,4); rime(5.76,5.99,.22,.07,z,0,6)
    if niveau == 2: rime(4.42,4.83,.275,.115,z,0,1); rime(5.18,5.69,.280,.135,z,0,4); rime(5.75,6.02,.25,.09,z,0,6); rime(3.80,3.94,.24,.08,z,0,8); rime(4.89,5.00,.25,.07,z,0,9)
    if niveau in (3,4,5):
        if niveau == 3: rime(4.60,4.82,.22,.10,z,0,1); rime(5.44,5.68,.23,.10,z,0,4); rime(5.76,6.0,.22,.08,z,0,6)
        for x, R, n in (((4.70,.19,13),(5.54,.19,17)) if niveau == 3 else ((5.70,.15,6),) if niveau == 5 else ((4.76,.19,6),(5.60,.18,13))):
            for k in range(n): t = 2*pi*k/n+random.uniform(-.2,.2); gr = k%3 == 0; eclat((x+random.uniform(-.08,.10),R*math.cos(t),z+R*math.sin(t)),(-random.uniform(.15,.8)*(.4 if niveau == 5 else 1),math.cos(t),math.sin(t)),random.uniform(.40,.56) if gr else random.uniform(.24,.34),random.uniform(.075,.10) if gr else random.uniform(.045,.065),True,random.choice((5,6)))
    random.setstate(st)
CONT = [(2.30,.52),(2.55,.60),(3.35,.46),(3.62,.30),(3.62,-.14),(3.35,-.34),(2.30,-.40)]
def ajuster(objs, c, larg, haut):
    'Met un groupe d objets a la taille voulue (x, z) autour du point c.'
    bpy.context.view_layer.update(); P = [o.matrix_world@v.co for o in objs for v in o.data.vertices]; lo, hi = (Vector([f(p[i] for p in P) for i in range(3)]) for f in (min,max)); s = min(larg/(hi.x-lo.x), haut/(hi.z-lo.z))
    for o in objs: o.matrix_world = Matrix.Translation(Vector(c))@Matrix.Scale(s,4)@Matrix.Translation(-(lo+hi)/2)@o.matrix_world
def corps_A(z):
    'LE COMPRESSEUR : bati en email creme ouvert sur deux pistons en V, bielles et vilebrequin visibles.'
    profil([(2.30,.38),(2.30,.54),(2.55,.63),(3.35,.50),(3.64,.33),(3.64,.20),(3.32,.35),(2.55,.43)], .54, M['CREME'], 'bati haut', bev=.03); profil([(2.30,-.20),(3.42,-.17),(3.64,-.04),(3.64,-.18),(3.36,-.37),(2.30,-.42)], .54, M['CREME'], 'bati bas', bev=.03)
    boite((2.36,0,.08),(.13,.52,.72),M['CREME'],.03); boite((3.57,0,.08),(.13,.52,.42),M['CREME'],.03); boite((2.95,.16,.08),(1.2,.08,.70),M['NOIR'],.01)
    m = pl.moteur((0,0,0),(0,-1,0),.3,2,'V',1.5,M['VIF']); ajuster(m,(2.95,-.10,.10),1.02,.60)
    for k, o in enumerate(m): o.data.materials.clear(); o.data.materials.append(M[('ACIER','VIF','LAITON')[k%3]])
    axe_ = tour([(.0,.10),(.03,.115),(.06,.115),(.075,.08)], M['LAITON'], (2.95,-.24,-.06), 'Y', n=6)
    for x, zz in ((2.36,.36),(2.36,-.20),(3.57,.22),(3.57,-.06)): pl.boulon_vrai((x,-.262,zz),(0,-1,0),.055,.08,'hexa',None,M['VIF'])
    _ecrit('AZOTE', (2.80,-.274,.505), .115, M['VIDE']); plaque(2.86,-.295,.74,.135,-.275,['PRESSION MAX 200 BARS'],t=.058)
def corps_B(z):
    'LE COFFRET : carter vert rivete, grande plaque emaillee bleue des rues de Paris, manometre et levier.'
    profil(CONT, .52, M['SARCELLE'], 'carter', bev=.05); bleu = peinture('email bleu', (.006,.028,.13), (.50,.48,.42), usure=1.2, rouille=.9, coat=.9); blanc = simple('email blanc', (.72,.70,.62), .25)
    boite((2.86,-.272,.10),(.90,.03,.54),blanc,.03,nom='plaque emaillee'); boite((2.86,-.284,.10),(.85,.03,.49),bleu,.025); _ecrit('AZOTE', (2.86,-.302,.165), .245, blanc, 'bahnschrift.ttf', .003); _ecrit('-196 °C   DANGER', (2.86,-.302,-.055), .085, blanc)
    for x in (2.50,3.22):
        for zz in (-.10,.30): pl.boulon_vrai((x,-.300,zz),(0,-1,0),.034,.05,'dome',None,M['VIF'])
    manometre(3.44,-.24,.08,.13,.9); rivets((2.42,.47),(3.28,.40),9,-.262,.022); rivets((2.42,-.32),(3.30,-.275),9,-.262,.022); levier(2.66,-.262,-.235,.26)
    profil([(2.62,.58),(2.70,.68),(3.18,.62),(3.24,.49)], .20, M['NOIR'], bev=.02)
def corps_C(z):
    'LA FONTE : culasse massive en fonte noire, ailettes de refroidissement, plaque laiton.'
    profil(lisse([(2.28,.46),(2.55,.57),(3.30,.46),(3.64,.30),(3.66,-.12),(3.36,-.34),(2.80,-.40),(2.28,-.40)],5), .54, M['NOIR'], 'culasse', bev=.10, seg=5)
    for k in range(9): x = 2.48+k*.105; h = .69-abs(k-2.5)*.018; profil([(x-.018,.16),(x-.018,h-.02),(x,h),(x+.018,h-.02),(x+.018,.16)], .70, M['NOIR'], 'ailette', bev=.008)
    plaque(2.92,-.105,.92,.30,-.285,['AZOTE LIQUIDE','PRESSION MAX 200'],t=.092); manometre(3.50,-.27,.22,.12,.8)
    tour([(0,.050),(.10,.045),(.22,.032)], M['VIF'], (2.42,-.26,.05), 'Y', n=20); cable([(2.42,-.46,.05),(2.40,-.56,-.02),(2.36,-.60,-.12)], .030, M['VIF']); sphere(.062,(2.35,-.61,-.16),M['BAKE'])
    for x in (2.46,3.38): pl.boulon_vrai((x,-.275,-.29),(0,-1,0),.055,.08,'hexa',None,M['VIF'])
def corps_D(z):
    'LE HUBLOT : gros hublot en laiton, l azote tourne derriere le verre avec ses engrenages.'
    profil(CONT, .52, M['CREME'], 'carter', bev=.05); c = (2.96,-.255,.09)
    tour([(0,.27),(0,.385),(.045,.395),(.075,.375),(.11,.32),(.11,.27)], M['LAITON'], c, 'Y', ferme=True, n=72); tour([(-.02,.28),(.012,.28)], M['AZOTE'], c, 'Y', n=48)
    pl.engrenage((2.89,-.292,.15),(0,-1,0),.155,18,.03,.05,M['ACIER']); pl.engrenage((3.08,-.300,-.02),(0,-1,0),.095,11,.03,.03,M['LAITON']); [tour([(0,.035),(.03,.03)], M['VIF'], p, 'Y', n=6) for p in ((2.89,-.302,.15),(3.08,-.312,-.02))]
    o = sphere(.272,(c[0],-.335,c[2]),M['VERRE'],(1,.30,1))
    for k in range(8): t = 2*pi*k/8+.2; pl.boulon_vrai((c[0]+.345*math.cos(t),-.325,c[2]+.345*math.sin(t)),(0,-1,0),.036,.05,'hexa',None,M['VIF'])
    plaque(2.86,-.345,.74,.10,-.268,['PRESSION MAX 200 BARS'],t=.052); _ecrit('AZOTE', (2.50,-.263,.47), .13, M['VIDE']); manometre(3.48,-.25,.12,.105,.9)
def corps_E(z):
    'Melange A + B : carter vert rivete, plaque emaillee bleue, compresseur en V apparent.'
    bleu = peinture('email bleu', (.004,.016,.095), (.50,.48,.42), usure=1.2, rouille=.9, coat=.35); blanc = simple('email blanc', (.72,.70,.62), .25); cyl = brosse('cylindre froid', (.24,.25,.26), .3, rouille=.3, givre=(8,12,.75))
    profil([(2.30,.40),(2.30,.57),(2.55,.68),(3.35,.55),(3.65,.36),(3.65,.21),(3.32,.41),(2.55,.53)], .54, M['SARCELLE'], 'arceau', bev=.03); profil([(2.30,-.05),(3.50,-.05),(3.65,-.01),(3.65,-.16),(3.37,-.41),(2.30,-.45)], .54, M['SARCELLE'], 'socle', bev=.035)
    boite((2.355,0,.20),(.12,.53,.56),M['SARCELLE'],.03); boite((3.58,0,.12),(.12,.53,.36),M['SARCELLE'],.03); boite((2.95,.17,.18),(1.22,.08,.72),M['NOIR'],.01)
    C = Vector((2.96,-.13,.075)); pl.engrenage((C.x,.05,C.z),(0,-1,0),.20,24,.05,.05,M['LAITON'])
    for s in (-1,1):
        d = Vector((s*.80,0,.60)).normalized(); o = C+Vector((0,.03*s,0)); q = [(.175,.088),(.185,.105)]
        for k in range(5): a = .195+k*.036; q += [(a,.098),(a+.006,.132),(a+.016,.132),(a+.022,.098)]
        orienter(tour(q+[(.385,.105),(.40,.105)], cyl, n=48, nom='cylindre'), o, d); orienter(tour([(.40,.118),(.425,.118),(.44,.095),(.455,.05)], M['LAITON'], n=40, nom='culasse'), o, d)
        orienter(tour([(.125,.074),(.18,.074)], M['VIF'], n=32, nom='piston'), o, d); orienter(tour([(.0,.026),(.13,.020)], M['VIF'], n=12, nom='bielle'), o+Vector((0,-.03,0)), d); axe_ = o+d*.445
        for k in range(4): t = 2*pi*k/4+.4; orienter(tour([(.42,.014),(.447,.014)], M['VIF'], n=6), o+d.to_track_quat('X','Z')@Vector((0,.095*math.cos(t),.095*math.sin(t))), d)
        cable([tuple(axe_),tuple(axe_+d*.05+Vector((0,.02,.0))),tuple(axe_+Vector((s*.02,.10,.09)))], .024, M['CUIVRE'])
    tour([(-.02,.105),(.02,.115),(.05,.115),(.06,.10)], M['ACIER'], tuple(C+Vector((0,-.02,0))), 'Y', n=48); tour([(.05,.042),(.09,.042),(.10,.03)], M['LAITON'], tuple(C+Vector((0,-.02,0))), 'Y', n=6); tour([(.05,.020),(.075,.018)], M['VIF'], tuple(C+Vector((.065,-.02,.035))), 'Y', n=20)
    boite((2.79,-.272,-.245),(.90,.03,.31),blanc,.025,nom='plaque emaillee'); boite((2.79,-.284,-.245),(.86,.03,.27),bleu,.02); _ecrit('AZOTE', (2.79,-.302,-.205), .165, blanc, 'bahnschrift.ttf', .003); _ecrit('-196 °C   200 BARS MAX', (2.79,-.302,-.335), .055, blanc)
    for x in (2.40,3.18):
        for zz in (-.345,-.145): pl.boulon_vrai((x,-.300,zz),(0,-1,0),.028,.04,'dome',None,M['VIF'])
    manometre(3.43,-.255,-.13,.115,.9); rivets((2.42,.545),(2.56,.605),2,-.272,.020); rivets((2.68,.585),(3.30,.485),7,-.272,.020); [pl.boulon_vrai((x,-.268,zz),(0,-1,0),.045,.06,'hexa',None,M['VIF']) for x, zz in ((2.355,.33),(3.58,.18))]
def corps_F(z):
    'Corps E avec les memes pieces des deux cotes (version validee).'
    av = set(bpy.context.scene.objects); corps_E(z); bpy.context.view_layer.update(); S = Matrix.Diagonal((1,-1,1,1)); n = 0
    tour_ = lambda x: Matrix.Translation((x,0,0)) @ Matrix.Rotation(pi,4,'Z') @ Matrix.Translation((-x,0,0))
    for o in list(set(bpy.context.scene.objects)-av):
        c = sum((o.matrix_world@Vector(p) for p in o.bound_box), Vector())/8
        if abs(c.y-.17) < .01 and o.dimensions.x > 1: o.scale.y *= .3; o.location.y = 0; continue          # fond noir ramene au milieu
        if abs(c.y) < .02: continue
        plaque_ = c.y < -.25 and c.z < -.10 and c.x < 3.25; cadran = c.y < -.25 and abs(c.x-3.43) < .13 and abs(c.z+.13) < .13
        d = o.copy(); bpy.context.scene.collection.objects.link(d); d.matrix_world = (tour_(2.79) if plaque_ else tour_(3.43) if cadran else S) @ o.matrix_world; n += 1
    av = set(bpy.context.scene.objects); [boucle(x, -.44, -.14, .13) for x in (.78,1.66)]; bpy.context.view_layer.update()
    for o in set(bpy.context.scene.objects)-av: o.matrix_world = S @ o.matrix_world
    print('ARME 54C corps F, copies a gauche :', n)
CORPS = dict(A=corps_A, B=corps_B, C=corps_C, D=corps_D, E=corps_E, F=corps_F)
def bois_doux():
    def b(g): f = g.bruit(7,6,.7,(16,16,.7)); n = g.bruit(2.2,3); c = g.mel(g.rampe(f,.3,.7), (.034,.013,.006), (.150,.062,.025)); return g.mel(g.op('MULTIPLY', g.rampe(n,.45,.7), .5), c, (.030,.011,.005)), g.rampe(f,.3,.7,.3,.5), cst(g,0), f
    return usee('noyer lisse', b, nu=(.24,.13,.065), rouille=0, coul=.35, coat=.4, force=.3, dist=.010)
def chanvre():
    def b(g): f = g.bruit(60,5,.7); n = g.bruit(6,4); return g.mel(g.op('MULTIPLY', g.rampe(n,.45,.7), .7), g.mel(g.rampe(f,.3,.7), (.10,.062,.028), (.34,.235,.12)), (.045,.028,.014)), cst(g,.85), cst(g,0), f
    return usee('chanvre', b, nu=(.42,.31,.17), rouille=0, usure=.3, force=.6, dist=.010)
def cordage(pts, r, pas=5.2):
    'Vrai cordage : trois torons enroules l un sur l autre le long du trace.'
    P = [Vector(p) for p in pts]; S = [0]
    for a, b in zip(P, P[1:]): S.append(S[-1]+(b-a).length)
    for j in range(3):
        q = []; k = 0; N = int(S[-1]/(r*pas)*7)
        for i in range(N+1):
            s = S[-1]*i/N
            while k < len(S)-2 and S[k+1] < s: k += 1
            u = (s-S[k])/max(1e-6,S[k+1]-S[k]); T = (P[min(k+1,len(P)-1)]-P[max(k-1,0)]).lerp(P[min(k+2,len(P)-1)]-P[k], u).normalized(); A = T.cross(Vector((0,0,1) if abs(T.z) < .8 else (1,0,0))).normalized(); B = T.cross(A); w = 2*pi*(s/(r*pas)+j/3)
            q.append(tuple(P[k].lerp(P[k+1],u)+(A*math.cos(w)+B*math.sin(w))*r*.50))
        cable(q, r*.56, M['CORDE'], nom='toron', res=2)
def poi_A():
    'LE BOIS : poignee quadrillee a medaillon, poignee avant tournee, viroles laiton.'
    poignee(2.40,-.46); pontet(2.86,-.46); _face(tour([(0,.075),(.015,.075),(.022,.062)], M['LAITON'], (2.47,-.205,-.86), n=32), -1); _ecrit('54', (2.47,-.230,-.86), .075, M['VIDE'])
    poignee_avant(4.35,-.36,.90); o = tour([(-.93,.09),(-.90,.125),(-.80,.135),(-.76,.125)], M['LAITON'], (4.35,0,-.36), 'Z'); o.rotation_euler = (0,-R90+.12,0)
def poi_B():
    'LE BALEINIER : bois lace de cuir, poignee avant en corde de marin.'
    g = M.pop('GRIP'); poignee(2.40,-.46); M['GRIP'] = g; pontet(2.86,-.46); M['CORDE'] = chanvre()
    tour([(-.95,.085),(-.02,.085)], M['NOIR'], (4.35,0,-.36), 'Z'); cordage([(4.35+.108*math.cos(k*pi/12),.108*math.sin(k*pi/12),-.47-.75*k/264) for k in range(265)], .036); [tour([(a,.11),(a+.03,.15),(a+.07,.15),(a+.09,.11)], M['NOIR'], (4.35,0,-.36), 'Z') for a in (-.98,-.09)]
    cordage(courbe([(4.35,-.13,-.52),(4.49,-.17,-.60),(4.56,-.15,-.84),(4.52,-.14,-1.10),(4.55,-.14,-1.34)],10), .032); tour([(-1.10,.045),(-1.08,.055),(-1.02,.055),(-1.00,.045)], M['CUIVRE'], (4.525,-.14,0), 'Z', n=24); [tore(.128,.012,M['CUIVRE'],(4.35,0,z0),(0,R90,0)) for z0 in (-.475,-1.21)]
def poi_C():
    'LE GARDE-MAIN : fut en noyer sous le canon, lanieres de cuir, comme un vrai fusil.'
    poignee(2.40,-.46); pontet(2.86,-.46); garde_main(3.72,5.10,-.80,-.38,.42); [boite((x,0,-.40),(.08,.46,.10),M['NOIR'],.015) for x in (3.86,4.96)]; attache(5.02,-.78)
def poi_D():
    'LA TRANCHEE : garde a pointes facon couteau de 14-18, etrier de fer a l avant.'
    g = M['GRIP']; M['GRIP'] = bois_doux(); poignee(2.40,-.46); M['GRIP'] = g; pontet(2.86,-.46)
    c = [(3.50,-.66),(3.46,-.92),(3.22,-1.20),(2.92,-1.42),(2.56,-1.52),(2.30,-1.47)]; croc([(x,zz) for x, zz in c],[.10,.115,.12,.12,.11,.09],[.035,.045,.05,.05,.045,.035],'NOIR',[(-1,-.6),(-1,.6),(-.7,1),(.7,1),(1,.6),(1,-.6),(.7,-1),(-.7,-1)])
    [pointe((x,0,zz),d,.26,.062,'CROC') for x, zz, d in ((3.48,-.93,(1,0,-.25)),(3.24,-1.22,(.85,0,-.6)),(2.93,-1.45,(.6,0,-.9)))]
    cable([(3.98,0,-.38),(3.98,0,-.74),(4.10,0,-.94),(4.72,0,-.94),(4.84,0,-.74),(4.84,0,-.38)], .050, M['NOIR']); tour(courbe([(4.14,.085),(4.18,.115),(4.41,.125),(4.64,.115),(4.68,.085)],5), M['BOIS'], (0,0,-.945)); [tour([(x,.10),(x+.05,.10)], M['LAITON'], (0,0,-.945), n=32) for x in (4.10,4.67)]
    [pointe((4.86,0,zz),(1,0,-.2),.22,.050,'CROC') for zz in (-.60,-.78)]; [boite((x,0,-.40),(.16,.24,.10),M['NOIR'],.02) for x in (3.98,4.84)]
def poi_E():
    'LE BALEINIER COUCHE : meme bois lace, corde enroulee a l horizontale sous le canon.'
    g = M.pop('GRIP'); poignee(2.40,-.46); M['GRIP'] = g; pontet(2.86,-.46); M['CORDE'] = chanvre(); zc = -.655; x0, x1 = 3.74, 4.66
    ray = lambda u: .112+.026*math.sin(pi*u); n = 13*24
    tour([(x0,.09),((x0+x1)/2,.115),(x1,.09)], M['NOIR'], (0,0,zc)); cordage([(x0+(x1-x0)*k/n, ray(k/n)*math.cos(k*pi/12), zc+ray(k/n)*math.sin(k*pi/12)) for k in range(n+1)], .036)
    for x, s in ((x0,-1),(x1,1)):
        tour([(x-.01*s,.10),(x+.01*s,.165),(x+.07*s,.165),(x+.10*s,.13),(x+.16*s,.12),(x+.18*s,.08)], M['NOIR'], (0,0,zc), n=40); tour([(x-.035*s,.150),(x-.02*s,.166),(x+.005*s,.166),(x+.01*s,.150)], M['CUIVRE'], (0,0,zc), n=40)
        boite((x+.10*s,0,(zc-.38)/2-.02),(.09,.13,.30),M['NOIR'],.02); pl.boulon_vrai((x+.10*s,-.068,-.50),(0,-1,0),.040,.05,'hexa',None,M['VIF'])
    cordage(courbe([(4.52,-.15,-.70),(4.60,-.19,-.80),(4.63,-.17,-.96),(4.60,-.16,-1.12),(4.64,-.16,-1.26)],10), .030); tour([(-1.02,.043),(-1.00,.053),(-.95,.053),(-.93,.043)], M['CUIVRE'], (4.625,-.165,0), 'Z', n=24)
def poi_F():
    'LE BALEINIER INCLINE : corde de marin, poignee avant penchee vers la bouche.'
    g = M.pop('GRIP'); poignee(2.40,-.46); M['GRIP'] = g; pontet(2.86,-.46); M['CORDE'] = chanvre(); P = Vector((3.92,0,-.46)); d = Vector((.60,0,-.80)).normalized(); b = Vector((.80,0,.60)).normalized(); L = .98
    ray = lambda u: .108+.024*math.sin(pi*u); pt = lambda s, a, r: P+d*s+(b*math.cos(a)+Vector((0,1,0))*math.sin(a))*r; piece = lambda q, m, n=40: orienter(tour(q, M[m], n=n), P, d)
    n = 11*24; s0, s1 = .17, .88; piece([(.0,.09),(L/2,.112),(L-.02,.09)], 'NOIR'); cordage([tuple(pt(s0+(s1-s0)*k/n, k*pi/12, ray(k/n))) for k in range(n+1)], .035)
    piece([(-.06,.13),(.02,.150),(.09,.155),(.13,.150),(.14,.10)], 'NOIR'); piece([(s1+.03,.10),(s1+.04,.150),(s1+.10,.165),(s1+.15,.150),(s1+.19,.09)], 'NOIR')
    for s in (.150,s1+.035): piece([(s-.018,.142),(s-.006,.157),(s+.006,.157),(s+.018,.142)], 'CUIVRE')
    boite((3.93,0,-.43),(.52,.24,.09),M['NOIR'],.025); [pl.boulon_vrai((x,-.122,-.43),(0,-1,0),.040,.05,'hexa',None,M['VIF']) for x in (3.74,4.12)]
    a = pt(.80,-1.9,.155); cordage(courbe([tuple(a+Vector(v)) for v in ((0,.02,0),(.07,-.05,-.05),(.11,-.05,-.20),(.08,-.04,-.36),(.12,-.04,-.52))],10), .029); c = a+Vector((.105,-.045,0)); tour([(c.z-.31,.041),(c.z-.29,.051),(c.z-.24,.051),(c.z-.22,.041)], M['CUIVRE'], (c.x-.005,c.y,0), 'Z', n=24)
def poi_G():
    'LE BALEINIER, version retenue : poignee avant penchee vers le tireur, noyer tourne, corde dans une gorge, ferrure forgee.'
    g = M.pop('GRIP'); poignee(2.40,-.46); M['GRIP'] = g; pontet(2.86,-.46); M['CORDE'] = chanvre(); bois_ = bois_doux(); P = Vector((4.55,0,-.46)); d = Vector((-.56,0,-.83)).normalized(); b = Vector((-d.z,0,d.x)).normalized()
    pt = lambda s, a, r: P+d*s+(b*math.cos(a)+Vector((0,1,0))*math.sin(a))*r; piece = lambda q, m, n=56: orienter(tour(q, M[m] if isinstance(m,str) else m, n=n), P, d)
    profil([(4.20,-.39),(4.98,-.39),(4.96,-.46),(4.78,-.49),(4.67,-.56),(4.60,-.66),(4.36,-.52),(4.20,-.47)], .19, M['NOIR'], 'ferrure', bev=.025); [pl.boulon_vrai((x,-.098,-.432),(0,-1,0),.040,.05,'hexa',None,M['VIF']) for x in (4.29,4.88)]
    piece([(.09,.10),(.10,.135),(.17,.145),(.19,.135)], 'NOIR'); piece([(.18,.10),(.19,.128),(.24,.143),(.30,.150),(.325,.146),(.335,.10)], bois_); piece([(.30,.098),(.80,.098)], 'NOIR')
    piece([(.765,.10),(.775,.146),(.80,.152),(.87,.158),(.94,.150),(.985,.130)], bois_); piece([(.975,.10),(.985,.140),(1.02,.146),(1.06,.138),(1.09,.105),(1.10,.03)], 'NOIR')
    s0, s1, n = .372, .728, 8*24; cordage([tuple(pt(s0+(s1-s0)*k/n, k*pi/12, .124+.006*math.sin(pi*k/n))) for k in range(n+1)], .026)
    for s in (.338,.352,.750,.764): piece([(s-.007,.128),(s-.004,.150),(s+.004,.150),(s+.007,.128)], 'CUIVRE')
    for s in (.262,.880): q = pt(s,-pi/2,.146); _face(tour([(-.01,.024),(.010,.022),(.018,.012),(.020,.001)], M['LAITON'], tuple(q), n=20), -1)
    e = pt(1.135,0,0); tore(.058,.013,M['LAITON'],tuple(e),(R90,0,0)); cordage(courbe([tuple(e+Vector(v)) for v in ((.01,.05,-.045),(-.01,-.03,-.06),(-.03,-.05,-.14),(-.01,-.04,-.25),(-.04,-.04,-.36))],10), .022); tour([(-.215,.030),(-.20,.038),(-.165,.038),(-.15,.030)], M['CUIVRE'], (e.x-.018,-.043,e.z), 'Z', n=24)
POIGNEES = dict(A=poi_A, B=poi_B, C=poi_C, D=poi_D, E=poi_E, F=poi_F, G=poi_G)
PEINTS = ('email sarcelle','email creme'); METAUX = ('fonte','inox','acier de bouche','crocs','fer de harpon','canon bleui'); BOISES = ('noyer verni','noyer quadrille','noyer debout','noyer lisse')
def camo(style):
    'Givre et camo : une couche posee par dessus les matieres finies.'
    for m in list(bpy.data.materials):
        n = m.name; peint, met, bo = n in PEINTS, n in METAUX, n in BOISES; autre = n in ('laiton','cuivre','nickel','cuir','porcelaine','chanvre','cylindre froid')
        if not (peint or met or bo or autre) or not m.use_nodes: continue
        g = G.__new__(G); g.m = m; g.t = m.node_tree; g.pos = g.n('ShaderNodeNewGeometry'); out = next(x for x in g.t.nodes if x.type == 'OUTPUT_MATERIAL'); dessous = out.inputs['Surface'].links[0].from_socket
        def couche(masque, col, rug=.5, met_=0., emi=None, force=0, coat=0, h=None, dist=.02):
            nonlocal dessous
            p = g.p = g.n('ShaderNodeBsdfPrincipled'); p.inputs['Roughness'].default_value = rug; p.inputs['Metallic'].default_value = met_; p.inputs['Coat Weight'].default_value = coat
            if isinstance(col, tuple): p.inputs['Base Color'].default_value = (*col,1)
            else: g.l(col, p.inputs['Base Color'])
            if emi: p.inputs['Emission Color'].default_value = (*emi,1); p.inputs['Emission Strength'].default_value = force
            if h: g.relief(h, .8, dist)
            x = g.n('ShaderNodeMixShader'); g.l(masque, x.inputs[0]); g.l(dessous, x.inputs[1]); g.l(p.outputs[0], x.inputs[2]); dessous = x.outputs[0]
        fin = g.bruit(28, 10, .8); cri = g.bruit(8, 10, .75); gros = g.bruit(1.3, 4); s = g.n('ShaderNodeSeparateXYZ'); g.l(g.pos.outputs['Normal'], s.inputs[0]); haut = s.outputs[2]
        bord = g.op('MULTIPLY', g.rampe(g.aretes(.07 if style == 'A' else .028), .02, .16), g.rampe(cri, .36, .54)); blanc = g.mel(g.rampe(fin, .35, .62), (.56,.74,.86), (.94,.98,1.))
        def fentes(ech, large, graine=0.):
            d = g.n('ShaderNodeTexNoise'); d.inputs['Scale'].default_value = 2.6; d.inputs['Detail'].default_value = 5; g.l(g.pos.outputs['Position'], d.inputs['Vector']); a = g.n('ShaderNodeVectorMath', operation='MULTIPLY_ADD'); g.l(d.outputs['Color'], a.inputs[0]); a.inputs[1].default_value = (.42,)*3; g.l(g.pos.outputs['Position'], a.inputs[2])
            b = g.n('ShaderNodeVectorMath', operation='ADD'); g.l(a.outputs[0], b.inputs[0]); b.inputs[1].default_value = (graine,)*3; v = g.n('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = ech; g.l(b.outputs[0], v.inputs['Vector']); return v.outputs['Distance']
        neige = lambda a, b: g.rampe(g.op('ADD', g.op('MULTIPLY', haut, .50), g.op('MULTIPLY', cri, .70)), a, b)
        if style == 'A':
            couche(g.op('MAXIMUM', neige(.72,.88), g.op('MULTIPLY', bord, .22)) if n == 'chanvre' else g.op('MAXIMUM', neige(.47,.60), g.op('MULTIPLY', bord, .9)), blanc, .7, h=g.op('ADD', g.op('MULTIPLY', cri, .5), g.op('MULTIPLY', fin, .4)), dist=.035)
        elif style == 'B' and not autre:
            d = fentes(1.7,0); ou = g.rampe(gros, .43, .52); halo = g.op('MULTIPLY', g.op('MULTIPLY', g.rampe(d, .10, .02), ou), g.rampe(cri, .42, .60)); couche(g.op('MULTIPLY', g.op('MAXIMUM', halo, bord), .85), blanc, .55, h=fin)
            couche(g.op('MULTIPLY', g.rampe(d, .030, .018), ou), (.02,.25,.6), .3, emi=(.02,.34,1.), force=3.2); couche(g.op('MULTIPLY', g.rampe(d, .008, .003), ou), (.4,.8,1.), .3, emi=(.30,.75,1.), force=4.5)
        elif style == 'C' and (peint or met):
            d = fentes(2.6,0); prof = degrade(g, g.bruit(2.4,8,.7), [(.36,(.001,.003,.008)),(.52,(.002,.014,.040)),(.66,(.006,.075,.17))]); couche(cst(g,.96), prof, .10, coat=1., h=g.bruit(5,3), dist=.012)
            couche(g.op('MULTIPLY', g.rampe(d, .020, .004), g.rampe(gros, .40, .56)), (.45,.75,.92), .35); couche(g.op('MAXIMUM', g.op('MULTIPLY', bord, .9), neige(.74,.84)), blanc, .6, h=fin)
        elif style == 'D' and (peint or met):
            d = fentes(1.9,0); prof = g.mel(g.rampe(g.bruit(2.6,7,.65), .38, .62), (.003,.012,.085), (.012,.050,.24)); couche(cst(g,.97), prof, .14, coat=1.)
            v = g.op('MULTIPLY', g.rampe(d, .030, .022), g.rampe(gros, .36, .44)); couche(v, g.mel(g.rampe(fin,.35,.65), (.62,.36,.09), (.95,.66,.24)), .24, 1., h=v, dist=.02); couche(g.op('MAXIMUM', g.op('MULTIPLY', bord, .6), neige(.78,.88)), blanc, .6, h=fin)
        g.l(dessous, out.inputs['Surface'])
CANONS = dict(A=can_A, B=can_B, C=can_C, D=can_D, E=lambda z: serpentin(z,1), F=lambda z: serpentin(z,2), G=lambda z: serpentin(z,3), H=lambda z: serpentin(z,4), I=lambda z: serpentin(z,5))
CHOIX = dict(tete='B', reservoir='D', canon='I', corps='F', poignees='G', camo='A')          # choix valides (ou provisoires) de chaque partie

def harpon(**autres):
    ch = {**CHOIX, **autres}; z = .10
    matieres_azote(3.4, 7.2); M['CRISTAL'] = cristal_mat(); M['BRUN'] = brun_mat((4.2,8.8)); M['CANON'] = bleui('canon bleui', 2.6, 9.5, (.045,.05,.058), givre=(4.6,9.2)); M['LAME'] = damas('fer de harpon', givre=(4.9,10.2), rouille=.5)
    RESERVOIRS[ch['reservoir']](z)
    CORPS[ch['corps']](z); profil([(1.9,-.34),(3.5,-.30),(3.4,-.48),(2.0,-.50)], .34, M['NOIR'], bev=.03); POIGNEES[ch['poignees']]()
    CANONS[ch['canon']](z); profil([(3.45,-.30),(5.78,-.33),(5.86,-.06),(5.98,-.06),(5.93,-.42),(3.6,-.44)], .15, M['NOIR'], bev=.02)
    tuyau([(3.3,-.12,.44),(3.6,-.16,.74),(4.9,-.16,.62),(5.75,-.13,.42),(6.10,-.10,.36)], .042); glacons(4.75,5.92,13,.05,-.34,0,(.07,.40)); TETES[ch['tete']](z)
    if ch.get('camo'): camo(ch['camo'])
CAM = (5.9,-12.2,2.3)
GROS = dict(t=('tete', (6.82,0,.08), (.72,-1,.30), 6.7), r=('reservoir', (1.40,0,.0), (-.22,-1,.30), 7.4), c=('canon', (4.90,0,.02), (.28,-1,.30), 6.4), b=('corps', (2.95,0,.06), (.08,-1,.24), 4.7), p=('poignees', (3.45,0,-.70), (.12,-1,.10), 7.4), g=('camo', (3.75,0,.02), (-.10,-1,.30), 10.6))          # gros plan de chaque partie : point vise, direction, distance

def retourner():
    'Cote gauche : la scene passe en miroir devant le meme eclairage (vue de controle seulement, ne pas exporter).'
    S = Matrix.Diagonal((1,-1,1,1)); bpy.context.view_layer.update()
    for o in [o for o in bpy.context.scene.objects if o.parent is None]: o.matrix_world = S @ o.matrix_world
    bpy.context.view_layer.update()
def remettre(f):
    'Retourne l image rendue, pour que les textes soient dans le bon sens.'
    import numpy as np; im = bpy.data.images.load(f); w, h = im.size; a = np.empty(w*h*4, 'f'); im.pixels.foreach_get(a); im.pixels.foreach_set(a.reshape(h,w,4)[:,::-1].ravel().copy()); im.filepath_raw = f; im.file_format = 'PNG'; im.save()

if __name__ == '__main__':
    # vues : une lettre de partie + une lettre de choix (tA, tB...) ; 'hero' = arme entiere avec les choix valides
    dossier, larg, ech, vues = sys.argv[sys.argv.index('--')+1:][:4]; larg = int(larg)
    for nom in vues.split(','):          # suffixe F : meme vue avec le corps F (heroF, gaucheF, joueurF)
        t = time.time(); F_ = nom in ('heroF','gaucheF','joueurF'); v = nom[:-1] if F_ else nom
        try:
            random.seed(542); vide(); V_ = []
            if v in ('hero','gauche','joueur'): harpon(**(dict(corps='F') if F_ else {}))
            else: part, p, d, dist = GROS[v[0]]; harpon(**{part: v[1]}); V_.append((Vector(p)+Vector(d).normalized()*dist, 72, os.path.join(dossier, v+'.png'), p))
            if v in ('gauche','joueur'): retourner()
            cible, cam, foc = cadrer((-10,-6.2,4.6) if v == 'joueur' else CAM); V_.append((cam, foc, os.path.join(dossier, nom+('' if v in ('hero','gauche','joueur') else '-arme')+'.png')))
            if v == 'joueur':
                l = bpy.data.lights.new('face joueur','AREA'); l.energy = 1100; l.size = 1.5; lo = bpy.data.objects.new('face joueur', l); bpy.context.scene.collection.objects.link(lo); lo.location = cible+(cam-cible)*.55+Vector((0,-3,3)); lo.rotation_euler = (cible-lo.location).to_track_quat('-Z','Y').to_euler(); boite((26,0,0), (.1,90,60), simple('fond loin', (.020,.030,.036), .9), 0)
            studio(cible, V_, int(ech), (larg, larg*9//16)); [remettre(V_[0][2])] if v in ('gauche','joueur') else None; print('ARME 54C', v, 'ok %.0f s' % (time.time()-t), 'objets', len(bpy.context.scene.objects), flush=True)
        except Exception: print('ECHEC', v, flush=True); traceback.print_exc(); sys.stderr.flush()
