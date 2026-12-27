# Pièces communes aux armes spéciales, au-dessus d'atelier.py
from atelier import *
M = {}
pi = math.pi

_texte = texte
def texte(s, pos, taille, mat, prof=.01):
    # lettrage propre, sans crasse, pour rester lisible
    for n, c, met in (('LAITON',(.72,.48,.17),.6),('CREME',(.62,.56,.42),0),('SARCELLE',(.012,.07,.085),0)):
        if mat == M.get(n): mat = simple('lettres '+n, c, .45, met)
    return _texte(s, pos, taille, mat, prof)

def lum(nom, col, force=2.2):
    g = G(nom); b = g.bruit(5, 6, .6)
    c = g.mel(g.rampe(b, .35, .7), tuple(x*.35 for x in col), col)
    g.l(c, g.p.inputs['Base Color']); g.l(c, g.p.inputs['Emission Color']); g.p.inputs['Emission Strength'].default_value = force*.55
    g.p.inputs['Roughness'].default_value = .3; return g.m

def verre_mat():
    g = G('verre'); p = g.p.inputs; p['Base Color'].default_value = (.93,.98,.97,1); p['Roughness'].default_value = .03
    p['Transmission Weight'].default_value = 1; p['IOR'].default_value = 1.12; p['Coat Weight'].default_value = 1; p['Coat Roughness'].default_value = .04; return g.m

def matieres():
    M.clear()
    M.update(ACIER=metal('acier', (.12,.13,.14), .34, rouille=.6), CANON=metal('canon', (.10,.106,.115), .28, rouille=.5),
      NOIR=metal('fonte', (.045,.049,.054), .5, usure=.9, rouille=.45), VIF=metal('vif', (.42,.43,.43), .2, nu=(.8,.8,.78), rouille=.65, usure=.8),
      POINTE=metal('pointe', (.34,.34,.34), .24, nu=(.85,.85,.83), rouille=.5, usure=1.2, metallic=.75),
      LAME=metal('lame', (.42,.43,.43), .2, nu=(.8,.8,.78), rouille=.65, usure=.8),
      LAITON=metal('laiton', (.36,.20,.06), .32, nu=(.8,.58,.26), rouille=.4), CUIVRE=metal('cuivre', (.38,.125,.055), .32, nu=(.85,.42,.24), rouille=.4),
      BRONZE=metal('bronze', (.20,.115,.04), .36, nu=(.68,.46,.2), rouille=.45),
      CREME=metal('creme', (.42,.37,.25), .5, nu=(.3,.29,.28), rouille=.95, usure=1, metallic=0.0),
      SARCELLE=metal('sarcelle', (.018,.095,.115), .45, nu=(.42,.42,.4), rouille=.85, metallic=0.0),
      BRIQUE=metal('brique', (.27,.028,.016), .48, nu=(.4,.38,.36), rouille=.8, metallic=0.0),
      OLIVE=metal('olive', (.075,.085,.035), .52, nu=(.4,.4,.37), rouille=.85, metallic=0.0),
      CERAM=metal('porcelaine', (.62,.58,.48), .16, nu=(.75,.7,.6), rouille=.45, usure=.4, metallic=0.0),
      PIERRE=metal('pierre', (.27,.25,.21), .85, nu=(.4,.38,.33), rouille=.35, usure=.6, metallic=0.0),
      GIVRE=metal('givre', (.12,.13,.14), .3, rouille=.4, givre=(3.6,6.4)), CUGIVRE=metal('cu givre', (.38,.125,.055), .32, nu=(.85,.42,.24), rouille=.3, givre=(3.9,6.9)),
      BOUTEILLE=metal('bouteille givree', (.36,.40,.42), .34, rouille=.6, givre=(.2,5.5)),
      BOIS=bois('noyer'), CUIR=cuir('cuir'), OSIER=bois('osier', (.17,.09,.035)), GOMME=simple('gomme', (.012,.012,.013), .62), VIDE=simple('ombre', (.002,.002,.002), .9),
      VERRE=verre_mat(), BLANC=simple('cadran', (.62,.56,.42), .5), ROUGE=simple('aiguille', (.5,.02,.01), .4), GLACE=glace('stalactite', force=.06))

def courbe(pts, n=8):
    r = []; N = len(pts); q = [Vector(p) for p in pts]
    for i in range(N-1):
        a, b, c, d = q[max(0,i-1)], q[i], q[i+1], q[min(N-1,i+2)]
        for j in range(n):
            t = j/n; r.append(tuple(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return r+[tuple(q[-1])]

def sphere(r, pos, mat, ech=(1,1,1), nom='sphere'):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=28, radius=r); bmesh.ops.scale(bm, vec=ech, verts=bm.verts)
    o = depuis_bm(bm, nom, mat); o.location = pos; return o
def tore(R, r, mat, pos, rot=(0,0,0), nom='anneau'):
    """Anneau dont l'axe est X avant rotation."""
    o = tour([(r*math.cos(a), R+r*math.sin(a)) for a in [2*pi*k/14 for k in range(14)]], mat, pos, ferme=True, n=72, nom=nom); o.rotation_euler = rot; return o
def disque(x, r, mat, y=0, z=0, e=.02): return tour([(0,r),(e,r)], mat, (x,y,z), nom='disque')

# ---------- structure ----------
def carc(x0, x1, z0, z1, l, mat, mat2='NOIR', txt=None, tx=None, tz=None, tt=.19, tm='LAITON', ch=.11, plaque=True):
    def ct(d):
        a,b,c,e = x0+d, x1-d, z0+d, z1-d
        return [(a,c+ch),(a,e-ch*1.6),(a+ch*1.6,e),(b-ch,e),(b,e-ch),(b,c+ch),(b-ch,c),(a+ch,c)]
    profil(ct(0), l, M[mat], 'carcasse', bev=.045); f = l/2
    if plaque:
        for s in (-1,1): profil(ct(.10), .05, M[mat2], 'platine', y=s*(l/2+.015), bev=.018)
        f = l/2+.04
        for x in (x0+.21, x1-.21):
            for z in (z0+.2, z1-.2): vis(x, -f+.002, z, M['VIF'], M['VIDE'], .042)
    if txt: texte(txt, (tx if tx else (x0+x1)/2, -f-.003, tz if tz is not None else (z0+z1)/2), tt, M[tm], .006)
    return f
def encoches(x, y, z, n=4, h=.18):
    for i in range(n): boite((x+i*.07, y, z+random.uniform(-.01,.01)), (.013,.012,h), M['VIF'], 0, (0,random.uniform(-.14,.14),0), 'encoche')
    boite((x+(n-1)*.035, y-.002, z), (n*.085,.012,.013), M['VIF'], 0, (0,-.38,0), 'encoche')
def poignee(x, z, mat='BOIS'):
    X, Z = x-2.26, z+.5
    profil(lisse([(a+X,b+Z) for a,b in [(2.26,-.48),(2.74,-.48),(2.70,-.74),(2.58,-1.02),(2.50,-1.38),(2.36,-1.50),(2.08,-1.44),(2.04,-1.30),(2.20,-1.0),(2.27,-.74)]], 6), .40, M.get('GRIP', M[mat]), 'poignee', bev=.12, seg=6)
    for k in range(0 if 'GRIP' in M else 7):
        c = -.78-k*.075; q = 2.47-k*.030
        cable([(q-.20+X,-.13,c+.03+Z),(q-.1+X,-.207,c+.01+Z),(q+.1+X,-.207,c-.03+Z),(q+.19+X,-.13,c-.05+Z)], .022, M['CUIR' if mat=='BOIS' else 'NOIR'], nom='grip')
    vis(2.47+X, -.195, -.63+Z, M['LAITON'], M['VIDE'], .05); boite((2.235+X,0,-1.47+Z), (.42,.36,.05), M['VIF'], .02, (0,.2,0), 'talon')
def pontet(x, z, deux=False):
    X, Z = x-2.72, z+.5
    cable([(a+X,0,b+Z) for a,b in [(2.72,-.48),(2.80,-.74),(3.0,-.86),(3.24,-.82),(3.36,-.66),(3.38,-.46)]], .04, M['NOIR'], nom='pontet')
    for d in ((0,.13) if deux else (.05,)): cable([(2.98+d+X,0,-.46+Z),(3.03+d+X,0,-.58+Z),(3.0+d+X,0,-.72+Z)], .036, M['VIF'], [1.1,1,.6], 'detente')
def base(x0, x1, z, grip, mat='BOIS', deux=False):
    """Sous-carcasse, poignée et détente. z = bas de la carcasse."""
    profil([(x0,z+.04),(x1,z+.04),(x1-.08,z-.12),(x0+.08,z-.12)], .38, M['NOIR'], 'dessous', bev=.025)
    poignee(grip, z-.10, mat); pontet(grip+.46, z-.10, deux)
def plaque_couche(x, z0, z1, l=.5):
    profil([(x+.1,z1+.03),(x-.05,z1-.06),(x-.07,z0+.08),(x+.04,z0-.03),(x+.12,z0-.02),(x+.08,z0+.1),(x+.08,z1-.1)], l, M['NOIR'], 'couche', bev=.03)
    for k in range(3): vis(x+.015, -l/2, z0+.12+k*(z1-z0-.24)/2, M['VIF'], M['VIDE'], .032)
def crosse_bois(x, z=0, deco='cuir'):
    profil(lisse([(x+.05,z+.22),(x+.05,z-.38),(x-.35,z-.50),(x-.75,z-.74),(x-1.02,z-.80),(x-1.06,z-.4),(x-1.03,z-.02),(x-.55,z+.10)], 6), .44, M['BOIS'], 'crosse', bev=.13, seg=6)
    plaque_couche(x-1.06, z-.82, z+.02, .48)
    profil([(x-.12,z+.22),(x+.12,z+.27),(x+.12,z-.42),(x-.08,z-.44),(x-.2,z-.3)], .50, M['ACIER'], 'ferrure', bev=.03)
    for a, b in ((-.03,.1),(-.03,-.28)): tour([(0,.045),(.02,.042),(.04,.02)], M['LAITON'], (x+a,-.25,z+b), 'Y', n=20)
    _deco(x-.62, z-.32, .3, deco)
def crosse_sciee(x, z=0, deco='cuir'):
    X, Z = x-2.06, z
    profil(lisse([(a+X,b+Z) for a,b in [(2.10,.34),(2.10,-.36),(1.72,-.42),(1.30,-.66),(.78,-1.00),(.52,-1.04),(.40,-.84),(.38,-.52),(.52,-.34),(1.0,-.10),(1.55,.22)]], 6), .46, M['BOIS'], 'crosse', bev=.13, seg=6)
    profil([(a+X,b+Z) for a,b in [(.56,-.27),(.36,-.44),(.34,-.90),(.46,-1.10),(.62,-1.09),(.54,-.9),(.52,-.5),(.66,-.30)]], .50, M['NOIR'], 'couche', bev=.03)
    profil([(a+X,b+Z) for a,b in [(1.62,.27),(1.98,.42),(2.06,.40),(2.06,-.42),(1.70,-.47),(1.60,-.30)]], .52, M['ACIER'], 'ferrure', bev=.03)
    for a,b in ((1.75,.16),(1.92,.24),(1.76,-.30),(1.94,-.30)): tour([(0,.045),(.02,.042),(.04,.02)], M['LAITON'], (a+X,-.26,b+Z), 'Y', n=20)
    _deco(x-.86, z-.42, .36, deco)
def _deco(x, z, h, deco):
    if deco == 'cuir':
        for k in range(5):
            a = x-.15+k*.075; q = z+k*.03
            cable([(a-.03,-.18,q+h),(a,-.255,q),(a+.04,-.17,q-h),(a+.04,.17,q-h),(a,.255,q),(a-.03,.18,q+h)], .042, M['CUIR'], nom='bandage', cyc=True)
    if deco == 'barbele': barbele(x-.25, x+.35, .26, h+.02, z, 4)
def crosse_metal(x, z=0, L=.95):
    for d in (.12,-.14): tour([(0,.07),(L,.07)], M['CANON'], (x-L,0,z+d), nom='tige')
    for d in (.12,-.14): tour([(0,.11),(.14,.11)], M['NOIR'], (x-.12,0,z+d), n=6, nom='ecrou')
    profil([(x-L-.02,z+.40),(x-L-.18,z+.42),(x-L-.24,z+.30),(x-L-.18,z-.52),(x-L-.02,z-.50),(x-L+.06,z-.30),(x-L+.06,z+.25)], .42, M['GOMME'], 'patin', bev=.05)
    for k in range(6): boite((x-L-.2+.0085*k, 0, z+.24-k*.12), (.05,.43,.03), M['NOIR'], .008)
    boite((x-L*.45,0,z-.01), (.10,.24,.42), M['ACIER'], .03, nom='entretoise'); vis(x-L*.45,-.12,z-.01,M['VIF'],M['VIDE'],.045)

# ---------- canons et mécanique ----------
def canon(x0, x1, r, z=0, y=0, mat='CANON', ep=None, dedans='VIDE', prof=.4):
    ep = ep or r*.24; tube(x0, x1, r, ep, M[mat], y, z, 'canon')
    d = dedans if not isinstance(dedans, str) else M[dedans]; disque(x1-prof, r-ep*.9, d, y, z)
def pavillon(pts, ep, mat, z=0, y=0):
    q = courbe(pts); return tour(q+[(x, r-ep) for x, r in reversed(q)], M[mat], (0,y,z), ferme=True, n=72, nom='pavillon')
def collier(x, r, z=0, y=0, l=.14, mat='NOIR', oreille=True):
    tour([(-l/2,r+.012),(-l/2+.02,r+.045),(l/2-.02,r+.045),(l/2,r+.012),(l/2,r-.02),(-l/2,r-.02)], M[mat], (x,y,z), ferme=True, nom='collier')
    if oreille: boite((x,y-r-.05,z), (l*.8,.1,.13), M['ACIER'], .02); vis(x, y-r-.095, z, M['VIF'], M['VIDE'], .04)
def dents(x, r, z=0, y=0, n=12, L=.26, mat='POINTE', b=.055, ouv=0, a0=.2):
    for k in range(n):
        a = 2*pi*k/n+a0; o = tour([(-.04,b),(L*.25,b*.85),(L,.004)], M[mat], (x, y+r*math.cos(a), z+r*math.sin(a)), n=4, nom='dent')
        d = Vector((1, ouv*math.cos(a), ouv*math.sin(a))).normalized(); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('X','Z')
def pointe(p, d, L=.25, b=.05, mat='POINTE', n=4):
    o = tour([(-.03,b),(L*.25,b*.85),(L,.004)], M[mat], p, n=n, nom='pointe'); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(d).normalized().to_track_quat('X','Z')
def ondule(x0, x1, r, amp, n, mat, pos=(0,0,0), axe='X', seg=48, dur=False):
    q = []; L = (x1-x0)/n
    for i in range(n):
        for t, h in (((0,0),(.5,1)) if dur else ((0,0),(.12,.55),(.3,.93),(.5,1),(.7,.93),(.88,.55))): q.append((x0+(i+t)*L, r+amp*h))
    q.append((x1, r)); return tour(q, M[mat], pos, axe, seg, 'ondule')
def ailettes(x0, x1, r, R, n, mat='ACIER', z=0, y=0):
    for k in range(n): tour([(-.022,R-.015),(-.01,R),(.01,R),(.022,R-.015),(.022,r),(-.022,r)], M[mat], (x0+(x1-x0)*k/(n-1),y,z), ferme=True, nom='ailette')
def bobine(x0, x1, r, z=0, y=0, n=12, mat='CUIVRE', joue=True, axe='X'):
    if axe == 'X':
        ondule(x0, x1, r-.03, .045, n, mat, (0,y,z))
        if joue:
            for x in (x0-.03, x1-.03): tour([(0,r+.05),(.02,r+.07),(.05,r+.07),(.07,r+.05)], M['NOIR'], (x,y,z))
def isolateur(x0, x1, r, n=3, pos=(0,0,0), axe='X'): return ondule(x0, x1, r*.6, r*.4, n, 'CERAM', pos, axe)
def helice(x, r, n, mat='VIF', z=0, y=0, moyeu=.3, pas=.6):
    tour([(-.05,r*moyeu),(.06,r*moyeu),(.2,r*moyeu*.5),(.26,.01)], M['NOIR'], (x,y,z), nom='moyeu')
    for k in range(n):
        o = boite((0,0,0), (.03, r*.36, r*.9), M[mat], .01, nom='pale')
        o.matrix_world = Matrix.Translation((x,y,z)) @ Matrix.Rotation(2*pi*k/n,4,'X') @ Matrix.Translation((0,0,r*.5)) @ Matrix.Rotation(pas,4,'Z')
def manometre(x, y, z, r=.17, a=.65):
    k = r/.18
    tour([(0,.18*k),(.10,.18*k),(.13,.165*k),(.13,.145*k),(.10,.14*k)], M['LAITON'], (x,y,z), 'Y', nom='manometre'); tour([(0,.142*k),(.105,.142*k)], M['BLANC'], (x,y,z), 'Y')
    for i in range(9):
        t = math.radians(-40+i*32.5); boite((x-.105*k*math.cos(t), y-.107, z+.105*k*math.sin(t)), (.034*k,.004,.009), M['VIDE'], 0, (0,t,0))
    boite((x-.035*k*math.cos(a), y-.111, z+.035*k*math.sin(a)), (.13*k,.006,.014), M['ROUGE'], 0, (0,a,0)); tour([(0,.018),(.02,.014)], M['NOIR'], (x,y-.106,z), 'Y')
def tuyau(pts, r, mat='CUIVRE', bouts=True):
    cable(pts, r, M[mat], nom='tuyau')
    if bouts:
        for p, q in ((pts[0],pts[1]), (pts[-1],pts[-2])):
            o = tour([(-.05,r*1.7),(.09,r*1.7),(.12,r*1.3)], M['LAITON'], p, n=6, nom='raccord'); o.rotation_mode='QUATERNION'; o.rotation_quaternion=(Vector(q)-Vector(p)).normalized().to_track_quat('X','Z')
def fiole(x0, x1, r, pos, mat, axe='X', plein=1, cage=0):
    L = x1-x0
    tour([(x0,r*.7),(x0+.03,r),(x1-.03,r),(x1,r*.7)], M['VERRE'], pos, axe, nom='verre'); tour([(x0+.03,r*.72),(x0+.03+(L-.06)*plein,r*.72)], mat, pos, axe, nom='liquide')
    for a, b in ((x0-.06,x0+.05),(x1-.05,x1+.06)): tour([(a,r*.95),(a+.02,r*1.14),(b-.02,r*1.14),(b,r*.95)], M['LAITON'], pos, axe, nom='culot')
    for k in range(cage):
        t = 2*pi*k/cage+.5
        if axe == 'X': boite((pos[0]+(x0+x1)/2, pos[1]+r*1.12*math.cos(t), pos[2]+r*1.12*math.sin(t)), (L,.022,.022), M['NOIR'], .005)
def barres(x0, x1, r, n, z=0, y=0, e=.03, mat='NOIR', a0=.2):
    for k in range(n):
        t = 2*pi*k/n+a0; tour([(x0,e),(x1,e)], M[mat], (0,y+r*math.cos(t),z+r*math.sin(t)), n=16, nom='barre')
def fentes(x, n, dx, y, z, w, h, rot=0):
    for k in range(n): boite((x+k*dx, y, z), (w,.02,h), M['VIDE'], .006, (0,rot,0), 'fente')
def ecrous(pts, y, r=.04, mat='VIF'):
    for x, z in pts: tour([(0,r*1.2),(.03,r*1.2),(.045,r)], M[mat], (x,y,z), 'Y', n=6, nom='ecrou')
def garde_main(x0, x1, z0, z1, l=.5, cuirs=True):
    m = (z0+z1)/2
    profil(lisse([(x0,m+.05),(x0+.1,z1),(x1-.12,z1),(x1,m+.05),(x1-.05,z0+.05),(x1-.2,z0),(x0+.16,z0),(x0+.02,z0+.08)], 5), l, M['BOIS'], 'garde-main', bev=.11, seg=6)
    if cuirs:
        for k in range(int((x1-x0-.4)/.066)):
            x = x0+.22+k*.066; h = l/2
            cable([(x,-h-.01,z1),(x+.02,-h-.025,m),(x+.03,-h*.7,z0-.01),(x+.02,0,z0-.03),(x+.01,h*.7,z0-.01),(x,h+.025,m),(x,h+.01,z1)], .034, M['CUIR'], nom='laniere')
        cable([(x,-h-.03,m),(x+.08,-h-.08,m-.15),(x+.07,-h-.08,z0-.2),(x+.12,-h-.06,z0-.36)], .022, M['CUIR'], [1,1,.9,.5], 'bout')
def chaine(a, b, creux=.25, r=.0145, k_=1.0):
    a, b = Vector(a), Vector(b); n = max(4, int(((b-a).length+creux)/(.092*k_)))
    f = lambda t: a.lerp(b,t)-Vector((0,0,creux*4*t*(1-t)))
    for k in range(n):
        t = k/(n-1); di = (f(min(1,t+.02))-f(max(0,t-.02))).normalized()
        o = cable([(x*k_,y*k_,0) for x,y in [(-.068,0),(-.035,.036),(.035,.036),(.068,0),(.035,-.036),(-.035,-.036)]], r*k_, M['VIF' if k%4 else 'NOIR'], nom='maillon', cyc=True, res=6)
        o.matrix_world = Matrix.Translation(f(t)) @ di.to_track_quat('X','Z').to_matrix().to_4x4() @ Matrix.Rotation(pi/2*(k%2)+.35, 4, 'X')
def barbele(x0, x1, ry, rz, z=0, tours=4, y=0):
    pts = [(x0+(x1-x0)*k/(tours*8), y+ry*math.cos(2*pi*k/8)*1.12, z+rz*math.sin(2*pi*k/8)*1.12) for k in range(tours*8+1)]
    cable(pts, .014, M['ACIER'], nom='barbele', res=6)
    for k in range(1, len(pts), 2):
        p = pts[k];
        for s in (-1,1): pointe(p, (s*.8, (p[1]-y)*2+random.uniform(-.4,.4), (p[2]-z)*2+random.uniform(-.4,.4)), .10, .013, 'VIF', 5)
        tore(.02, .012, M['ACIER'], p, (0,0,random.random()))
def lame(pts, e=.05, y=0, mat='LAME'): return profil(pts, e, M[mat], 'lame', y=y, bev=e*.48, seg=1)
def baionnette(x, z, L=1.0, h=.2, y=0):
    """Lame crantée sous le canon."""
    p = [(x,z+h*.5),(x+L*.72,z+h*.5),(x+L,z-h*.15),(x+L*.8,z-h*.42)]
    n = 7
    for k in range(n): a = x+L*.74-k*(L*.6/n); p += [(a,z-h*.62),(a-L*.3/n,z-h*.38)]
    p += [(x,z-h*.5)]; lame(p, .055, y); boite((x-.04,y,z), (.18,.14,h*1.5), M['NOIR'], .02, nom='garde'); vis(x-.04, y-.07, z, M['VIF'], M['VIDE'], .035)
def rail(x0, x1, z, l=.2):
    profil([(x0,z),(x0+.07,z+.1),(x1-.07,z+.1),(x1,z)], l, M['NOIR'], 'rail', bev=.02)
    for k in range(int((x1-x0-.2)/.085)): boite((x0+.13+k*.085,0,z+.1), (.03,l+.005,.03), M['VIDE'], 0)
def guidon(x, z): tour([(0,.04),(.05,.05),(.1,.04),(.12,.015)], M['LAITON'], (x,0,z), 'Z', nom='guidon')
def anse(x0, x1, z, h=.36, mat='NOIR', r=.05):
    cable([(x0,0,z),(x0+.03,0,z+h*.8),(x0+.2,0,z+h),(x1-.2,0,z+h),(x1-.03,0,z+h*.8),(x1,0,z)], r, M[mat], nom='anse')
    tour([(x0+.24,r*1.5),(x1-.24,r*1.5)], M['CUIR'], (0,0,z+h), nom='gaine')
def eclair(a, b, col, n=9, amp=.09, r=.012, br=2):
    a, b = Vector(a), Vector(b); p = [a.lerp(b,k/n)+(Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1)))*amp if 0<k<n else Vector()) for k in range(n+1)]
    def fil(q, r):
        o = cable(q, r, col, nom='eclair', res=2)
        for bp in o.data.splines[0].bezier_points: bp.handle_left_type = bp.handle_right_type = 'VECTOR'
    fil(p, r)
    for _ in range(br):
        i = random.randrange(1,n-1); q = [p[i]]
        for k in range(3): q.append(q[-1]+Vector((random.uniform(-.05,.14),random.uniform(-.12,.12),random.uniform(-.12,.12))))
        fil(q, r*.6)
def stalactites(x0, x1, z, n=14, L=(.08,.3), l=.1):
    for k in range(n):
        h = random.uniform(*L); tour([(0,.03),(h*.3,.02),(h*.7,.009),(h,.001)], M['GLACE'], (random.uniform(x0,x1),random.uniform(-l,l),z), n=12, nom='stalactite').rotation_euler = (0,pi/2,0)
def chien(x, z, y=0):
    profil([(x+a,z+b) for a,b in [(.42,.0),(.30,.26),(.10,.44),(0,.44),(.02,.35),(.16,.24),(.23,.04),(.30,-.06)]], .12, M['VIF'], 'chien', y=y, bev=.02)
def reservoir(x0, x1, r, z, mat, y=0, sangles=2, bande=None):
    tour([(a,b) for a,b in courbe([(x0,r*.35),(x0+r*.25,r*.8),(x0+r*.7,r),(x1-r*.7,r),(x1-r*.25,r*.8),(x1,r*.35)],6)], M[mat], (0,y,z), nom='reservoir')
    for k in range(sangles): collier(x0+(x1-x0)*(k+1)/(sangles+1), r, z, y, .1)
    if bande: a = (x0+x1)/2; tour([(a-.14,r+.004),(a+.14,r+.004)], M[bande], (0,y,z), nom='bande')

def cadrer(d=(5.0,-12.5,2.3), marge=.90):
    dg = bpy.context.evaluated_depsgraph_get(); pts = []
    for o in bpy.context.scene.objects:
        if o.type in ('MESH','CURVE','FONT'): e = o.evaluated_get(dg); m = e.to_mesh(); pas = max(1, len(m.vertices)//300); pts += [e.matrix_world @ v.co for v in list(m.vertices)[::pas]]; e.to_mesh_clear()
    lo, hi = (Vector([f(p[i] for p in pts) for i in range(3)]) for f in (min, max)); c = (lo+hi)/2; d = Vector(d).normalized()*16
    for _ in range(5):
        q = (-d).to_track_quat('-Z','Y'); R = q.to_matrix(); u, v = R.col[0], R.col[1]; cam = c+d; w = -d.normalized()
        X = [(p-cam).dot(u)/(p-cam).dot(w) for p in pts]; Y = [(p-cam).dot(v)/(p-cam).dot(w) for p in pts]
        c = c+u*(max(X)+min(X))/2*16+v*(max(Y)+min(Y))/2*16
    k = max((max(X)-min(X))/2/marge, (max(Y)-min(Y))/2*16/9/.72); return c, c+d, 18/k
