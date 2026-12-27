# Pieces propres au Gyroscope : bras forges, anneaux a cardan, noyau, tambour de gyrocompas.
from textures import *
from textures import _ecrit, _face
R90 = pi/2; GRA = (.26,.06,1)

def bois_fin(nom, col=(.075,.023,.010)):
    def b(g):
        v = onde(g, 1.1, 14, 6, 'Z', (.16,.8,1.)); f = g.bruit(9,5,.7,(.7,22,30)); c = g.mel(g.rampe(v,.1,.9), x_(col,.62), x_(col,1.35)); c = g.mel(g.op('MULTIPLY', g.rampe(f,.52,.68),.75), c, x_(col,.2))
        return c, g.rampe(f,.3,.7,.28,.5), cst(g,0), g.op('MULTIPLY', g.op('SUBTRACT', 1., g.rampe(f,.52,.7)), .5)
    return usee(nom, b, nu=(.20,.10,.05), rouille=0, coul=.35, coat=.7, force=.35, dist=.012)

def mats():
    matieres_pro(SARCELLE=peinture('sarcelle marine', (.012,.085,.115), (.34,.30,.22), rouille=.75, coat=.35),
      BRONZE=patine('bronze coule', (.33,.18,.06), .45, nu=(.85,.60,.28)), LAITON=patine('laiton use', (.58,.35,.11), .2, nu=(.92,.72,.38)),
      NOIR=fonte('fonte fine', (.040,.043,.048), force=.25, dist=.008), FORGE=fonte('acier forge', (.085,.09,.10), nu=(.55,.55,.54), usure=1.3, force=.3, dist=.012, rouille=.55),
      GRIFFE=bleui('griffe', 4.6, 8.4, (.09,.095,.11), usure=1.3, nu=(.75,.75,.76)), BOIS=bois_fin('acajou'), GRIP=noyer('acajou quadrille', (.12,.028,.012), quad=True))
    M['BLEU'] = simple('acier bleu', (.03,.07,.26), .22, 1.0); M['RUBIS'] = simple('rubis', (.45,.01,.03), .12); M['CULASSE'] = brosse('culasse', (.10,.10,.105), .34, rouille=.3)
    M['OBS'] = simple('obsidienne', (.010,.007,.016), .22)
    g = G('coeur'); g.p.inputs['Base Color'].default_value = (.1,.02,.5,1); g.p.inputs['Emission Color'].default_value = (.23,.035,1,1); g.p.inputs['Emission Strength'].default_value = 7; M['COEUR'] = g.m

def tige(a, b, r, mat, n=24, r2=None, nom='tige'):
    a, b = Vector(a), Vector(b); o = tour([(0,r),((b-a).length, r if r2 is None else r2)], M[mat] if isinstance(mat,str) else mat, a, n=n, nom=nom)
    o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (b-a).to_track_quat('X','Z'); return o

def bras(pts, mat, y=0, rx=0, ch=.32, n=9, nom='bras', bev=.012):
    """Barre forgee le long d'une courbe du plan XZ. pts = (x, z, demi-hauteur, demi-largeur). rx : rotation autour de l'axe du canon."""
    q = [Vector(p) for p in courbe([Vector(p) for p in pts], n)]; bm = bmesh.new(); an = []
    for i, p in enumerate(q):
        t = q[min(i+1,len(q)-1)]-q[max(i-1,0)]; t = Vector((t[0],0,t[1])).normalized(); no = Vector((-t.z,0,t.x)); h, w = max(p[2],.004), max(p[3],.004); c = min(h,w)*ch
        S = [(h,w-c),(h-c,w),(-h+c,w),(-h,w-c),(-h,-w+c),(-h+c,-w),(h-c,-w),(h,-w+c)]
        an.append([bm.verts.new(Vector((p[0],0,p[1]))+no*a+Vector((0,b,0))) for a, b in S])
    for A, B in zip(an, an[1:]):
        for k in range(8): bm.faces.new((A[k],A[(k+1)%8],B[(k+1)%8],B[k]))
    bm.faces.new(an[0]); bm.faces.new(an[-1][::-1])
    o = depuis_bm(bm, nom, M[mat], bev, 2); o.matrix_world = Matrix.Rotation(rx,4,'X') @ Matrix.Translation((0,y,0)); return o

def jante(R, e, w, mat, c=(0,0,0), mx=None, n=120, nom='jante', gorge=0):
    """Anneau usine plat, axe X par defaut. e : epaisseur radiale, w : demi-largeur, gorge : rainure sur le pourtour."""
    k = .018; p = [(-w,R-e/2+k),(-w+k,R-e/2),(w-k,R-e/2),(w,R-e/2+k),(w,R+e/2-k),(w-k,R+e/2)]
    if gorge: p += [(w*.4,R+e/2),(w*.3,R+e/2-gorge),(-w*.3,R+e/2-gorge),(-w*.4,R+e/2)]
    p += [(-w+k,R+e/2),(-w,R+e/2-k)]
    o = tour(p, M[mat], (0,0,0), n=n, nom=nom, ferme=True); o.matrix_world = Matrix.Translation(c) @ (mx or Matrix()); return o

def noyau(c, r, graine=3, debris=16, Rd=(1.35,2.1)):
    """Bille noire eclatee : coeur violet brulant sous des ecailles d'obsidienne, debris en orbite."""
    rd = random.Random(graine); c = Vector(c); o = sphere(r*.86, c, M['COEUR'], nom='coeur'); o.visible_shadow = False
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r); [setattr(v, 'co', (v.co+Vector([rd.uniform(-.24,.24)*r for _ in range(3)])).normalized()*r) for v in bm.verts]; F = [[v.co.copy() for v in f.verts] for f in bm.faces]; bm.free(); bm = bmesh.new()
    def ecaille(V, d, k, ep):
        m = sum(V, Vector())/3; N = m.normalized(); a = [bm.verts.new(m+(v-m)*k+N*d) for v in V]; b = [bm.verts.new(m*(1-ep)+(v-m)*k*.8+N*d) for v in V]
        bm.faces.new(a); bm.faces.new(b[::-1]); [bm.faces.new((a[i],b[i],b[(i+1)%3],a[(i+1)%3])) for i in range(3)]
    for V in F: ecaille(V, r*rd.choice((0,.02,.05,.05,.12,.26)), rd.uniform(.86,.965), .16)
    o = depuis_bm(bm, 'ecailles', M['OBS']); o.location = c; o.visible_shadow = False
    for k in range(debris):
        t = rd.uniform(0,2*pi); f = rd.gauss(0,.28); R = r*rd.uniform(*Rd); p = c+Vector((R*math.cos(t)*math.cos(f), R*math.sin(f)-.02, R*math.sin(t)*math.cos(f)))
        b = boite(p, tuple(rd.uniform(.05,.17)*r*1.2 for _ in range(3)), M[rd.choice(('OBS','OBS','FORGE','VIF','LAITON'))], .004, tuple(rd.uniform(0,3) for _ in range(3)), 'debris')
    l = bpy.data.lights.new('lueur','POINT'); l.energy = 260*r*r*4; l.color = (.35,.12,1); l.shadow_soft_size = r*.6; lo = bpy.data.objects.new('lueur', l); bpy.context.scene.collection.objects.link(lo); lo.location = c

def cardan(c, R, r, f=-R90+.75, b=.85, ext=True, axe='Y', grad=True, e=.13, w=.10, noy=None, pointes=True, l2=(.085,.055), l3=(.075,.045)):
    """Vrai montage a cardan : chaque anneau pivote sur le precedent, le noyau tient entre deux pointes."""
    c = Vector(c); A = Matrix.Rotation(-R90,4,'Z') if axe == 'Y' else Matrix()
    if ext:
        jante(R, e, w, 'LAITON', c, A)
        if axe == 'Y' and grad:
            for k in range(72): t = 2*pi*k/72; L = .085 if k%6==0 else .045; q = R+e/2-.022-L/2; boite(c+Vector((q*math.cos(t),-w-.001,q*math.sin(t))), (L,.006,.009), M['VIDE'], 0, (0,-t,0), 'graduation')
    R2, R3 = R-e/2-.13, R-e/2-.13-.17
    N = Matrix.Rotation(f,4,'Z'); u = Vector((-math.sin(f),math.cos(f),0)); K = Matrix.Rotation(b,4,u) @ N; v = Matrix.Rotation(b,4,u) @ Vector((0,0,1))
    jante(R2, *l2, 'VIF', c, N, nom='anneau 2'); jante(R3, *l3, 'BRONZE', c, K, nom='anneau 3')
    for s in (1,-1):
        z = Vector((0,0,s)); tige(c+z*(R2+.02), c+z*(R-e/2+.03), .028, 'VIF'); tige(c+z*(R2+.035), c+z*(R2+.075), .055, 'LAITON', 6)
        tige(c+s*u*(R3+.02), c+s*u*(R2+.075), .024, 'VIF'); tige(c+s*u*(R3+.03), c+s*u*(R3+.065), .045, 'LAITON', 6); tige(c+s*u*(R2+.04), c+s*u*(R2+.08), .045, 'LAITON', 6)
        if pointes: tige(c+s*v*(R3+.05), c+s*v*(R3-.08), .045, 'LAITON', 8); tige(c+s*v*(R3-.07), c+s*v*(r*1.12), .034, 'VIF', 16, .004)
    (noy or noyau)(c, r)

def tambour(c, R, w, mat='SARCELLE', cadran=True, nerv=12):
    """Carter rond de gyrocompas : bride boulonnee, nervures rayonnantes, cadran au centre. Axe Y."""
    x, _, z = c; h = w/2
    tour([(-h,R*.80),(-h+.05,R*.93),(-h+.10,R*.95),(h-.10,R*.95),(h-.05,R*.93),(h,R*.80)], M[mat], c, 'Y', 72, 'carter')
    for s in (-1,1): tour([(s*(h-.15)-.045,R*.94),(s*(h-.15)-.045,R*1.04),(s*(h-.15)+.045,R*1.04),(s*(h-.15)+.045,R*.94)], M['NOIR'], c, 'Y', 72, 'bride', ferme=True)
    for k in range(16): t = 2*pi*(k+.5)/16; _face(tour([(0,.030),(.03,.030),(.042,.022)], M['VIF'], (x+R*.985*math.cos(t),-h+.105,z+R*.985*math.sin(t)), n=6, nom='boulon'), -1)
    for k in range(nerv): t = 2*pi*k/nerv+.13; q = R*.67; boite((x+q*math.cos(t),-h-.012,z+q*math.sin(t)), (R*.27,.05,.035), M[mat], .012, (0,-t,0), 'nervure')
    if cadran:
        r = R*.50; tour([(0,r*1.06),(.05,r*1.06),(.10,r*1.0),(.10,r*.88),(.04,r*.86)], M['LAITON'], (x,-h,z), 'Y', 64, 'lunette'); tour([(0,r*.87),(.05,r*.87)], M['BLANC'], (x,-h,z), 'Y', 64)
        for k in range(36): t = 2*pi*k/36; L = r*(.17 if k%9==0 else .11 if k%3==0 else .06); q = r*.84-L/2; boite((x+q*math.cos(t),-h-.052,z+q*math.sin(t)), (L,.004,.012 if k%9==0 else .007), M['VIDE'], 0, (0,-t,0))
        for s, t in (('N',R90),('E',0),('S',-R90),('O',pi)): _ecrit(s, (x+r*.54*math.cos(t),-h-.054,z+r*.54*math.sin(t)), r*.24, M['VIDE'])
        for s, m in ((1,'ROUGE'),(-1,'VIDE')): o = bras([(0,0,.028,.004),(s*r*.50,0,.002,.004)], m, ch=.1, nom='aiguille'); o.matrix_world = Matrix.Translation((x,-h-.066,z)) @ Matrix.Rotation(-.6,4,'Y')
        tour([(0,r*.09),(.03,r*.07)], M['LAITON'], (x,-h-.055,z), 'Y', 20)

def griffes(pts, angles, mat='GRIFFE', **k): return [bras(pts, mat, rx=a, nom='griffe', **k) for a in angles]
def lueur_bouche(x, L, n=4, R=.22):
    """Rien qu'un point de gravite entre les pointes : quelques eclats aspires et de fins arcs."""
    sphere(.028, (x,0,0), M['COEUR']); rd = random.Random(8)
    for k in range(10): t = rd.uniform(0,2*pi); q = rd.uniform(.10,R); boite((x-rd.uniform(-.12,.35),q*math.cos(t),q*math.sin(t)), tuple(rd.uniform(.012,.035) for _ in range(3)), M['OBS'], .002, (t,t*2,k), 'debris')
