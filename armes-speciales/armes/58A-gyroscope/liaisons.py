# Quatre facons de fondre la roue et la vrille en une seule piece.
from gyro import *
from gyro import _face, _ecrit
from bouches import micro, tuyere, ZB
from corps import pol, T, tress, ZC
W0 = Vector((2.75,0,.10))          # centre de la roue

def lissage(a, b, x): t = max(0., min(1., (x-a)/(b-a))); return t*t*(3-2*t)
def interp(cles, t):
    for (a, *u), (b, *v) in zip(cles, cles[1:]):
        if t <= b: k = (t-a)/(b-a); k = k*k*(3-2*k); return [p+(q-p)*k for p, q in zip(u, v)]
    return list(cles[-1][1:])
def balaye(P, N, H, W, mat, nom='ruban'):
    """Barre a pans coupes le long d'une courbe 3D. P points, N direction exterieure, H et W demi-epaisseurs."""
    bm = bmesh.new(); an = []; n = len(P)
    for i in range(n):
        t = (P[min(i+1,n-1)]-P[max(i-1,0)]).normalized(); o = (N[i]-t*N[i].dot(t)).normalized(); s = t.cross(o); h, w = H[i], W[i]; c = min(h,w)*.35
        an.append([bm.verts.new(P[i]+o*u+s*v) for u, v in ((h,w-c),(h-c,w),(-h+c,w),(-h,w-c),(-h,-w+c),(-h+c,-w),(h-c,-w),(h,-w+c))])
    for A, B in zip(an, an[1:]): [bm.faces.new((A[j],A[(j+1)%8],B[(j+1)%8],B[j])) for j in range(8)]
    bm.faces.new(an[0]); bm.faces.new(an[-1][::-1]); return depuis_bm(bm, nom, M[mat], .010, 2)
def coupe(o, *outils, bev=.02):
    """Soustrait les outils de o, puis les supprime."""
    bv = [m for m in o.modifiers]; [o.modifiers.remove(m) for m in bv]
    for k in outils: m = o.modifiers.new('c','BOOLEAN'); m.operation = 'DIFFERENCE'; m.object = k; m.solver = 'EXACT'
    bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); o.modifiers.clear(); o.data = me
    for k in outils: bpy.data.objects.remove(k)
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=math.radians(38)); m = o.modifiers.new('b','BEVEL'); m.width = bev; m.segments = 3; m.limit_method = 'ANGLE'; m.angle_limit = math.radians(38); m.harden_normals = True; return o
def cylindre_y(c, r, l): return tour([(-l/2,r),(l/2,r)], None, c, 'Y', 128, 'outil')

def crosse_fondue():
    """Longue crosse d'acajou qui epouse l'arriere de la roue, sans goulot."""
    arc = [(2.75+1.34*math.cos(a), .10+1.34*math.sin(a)) for a in [math.radians(150+k*6) for k in range(12)]]
    bas = courbe([(arc[-1][0],arc[-1][1]),(1.35,-.70),(.75,-.80),(.06,-.98)], 6)[1:]; haut = courbe([(.02,.12),(.55,.20),(1.10,.44),arc[0]], 6)[:-1]
    profil(arc+[tuple(p) for p in bas]+[(-.02,-.45)]+[tuple(p) for p in haut], .40, M['BOIS'], 'crosse', bev=.075, seg=5)
    bras([(x,z,.035,.225) for x,z in [(2.75+1.375*math.cos(a), .10+1.375*math.sin(a)) for a in [math.radians(146+k*7.6) for k in range(11)]]], 'FORGE', n=3, nom='ferrure'); plaque_couche(-.02, -1.0, .14, .44)
    for x, z in ((1.42,.42),(1.36,-.44)): tour([(0,.05),(.02,.046),(.035,.02)], M['LAITON'], (x,-.20,z), 'Y', 20)
def cuivre(x0, x1, R, n=9):
    """Noyau de bobinages, visible par les ouvertures."""
    tour([(x0,R*.74),(x1,R*.74)], M['NOIR'], (0,0,ZC)); b = (x1-x0)*.13
    for k in range(n):
        a = 2*pi*k/n+.2
        for j in range(5): h = (.12+.114*j)*2.75/n; r = R-.012*j; u, v = x0+b*1.6-.03*j, x1-b*1.6+.03*j; m = (u+v)/2; cable([pol(u,r,a-h),pol(m,r+.01,a-h),pol(v,r,a-h),pol(v+.03,r-.02,a),pol(v,r,a+h),pol(m,r+.01,a+h),pol(u,r,a+h),pol(u-.03,r-.02,a)], .0165, M['CUIVRE'], nom='bobinage', cyc=True, res=6)

def f_vrille(t, a, x0=5.60, L=1.88): r = (.46+.40*math.sin(pi*min(1,t*1.02)))*(1-t**2.6)+.035; w = a+3.0*t**1.55; return Vector((x0+L*t, r*math.cos(w), ZB+r*math.sin(w)))
def eclats_bouts(f, angles, g=9):
    rd = random.Random(g)
    for a in angles:
        for j in range(3): t = rd.uniform(.60,.92); p = f(t,a); o = Vector((0,p.y,p.z-ZB)).normalized(); d = (f(t+.02,a)-p).normalized(); pointe(p+o*.02, d+o*rd.uniform(.5,1.1), rd.uniform(.09,.17), .022, 'VIF', 4)

def goutte():
    """A. Un seul carter fondu en goutte : il nait plat sur la roue et finit rond a la base des griffes."""
    crosse_fondue(); xs = [2.95+k*(5.66-2.95)/40 for k in range(41)]; N = 56; bm = bmesh.new(); an = []; OUT = []
    for x in xs:
        u = lissage(3.0,5.6,x); d = x-2.75; arc = math.sqrt(max(.01,1.33**2-d*d)) if d < .80 else None; dr = 1.062-.74*(d-.80)*(1-.30*lissage(.80,2.9,d)) ; h = arc if arc else max(.53,dr); w = .215+(.53-.215)*lissage(3.6,5.55,x); n = 7-5*lissage(3.6,5.5,x); z = .10-.05*u; OUT.append((x,h,w,z)); r = []
        for k in range(N): a = 2*pi*k/N; c, s = math.cos(a), math.sin(a); r.append(bm.verts.new((x, w*math.copysign(abs(c)**(2/n),c), z+h*math.copysign(abs(s)**(2/n),s))))
        an.append(r)
    for A, B in zip(an, an[1:]): [bm.faces.new((A[k],A[(k+1)%N],B[(k+1)%N],B[k])) for k in range(N)]
    bm.faces.new(an[0]); bm.faces.new(an[-1]); o = depuis_bm(bm, 'carter', M['SARCELLE'])
    fen = profil(lisse([(4.20,.34),(4.75,.30),(5.18,.24),(5.30,.07),(5.18,-.12),(4.75,-.19),(4.20,-.24),(4.10,.05)],6), 3, None, 'outil', bev=0); fond = tour([(5.30,.42),(5.9,.44)], None, (0,0,ZB), n=64, nom='outil')
    coupe(o, cylindre_y(tuple(W0),1.125,3), fen, fond); cuivre(4.05,5.34,.335)
    for s in (-1,1): cable([(4.10,s*.31,.05),(4.20,s*.315,.35),(4.75,s*.415,.31),(5.18,s*.49,.25),(5.31,s*.50,.07),(5.18,s*.49,-.13),(4.75,s*.415,-.20),(4.20,s*.315,-.25)], .026, M['LAITON'], nom='jonc', cyc=True)
    for s in (1,-1): bras([(2.75+1.40*math.cos(a),.10+s*1.40*math.sin(a),.05,.11) for a in (1.85,1.45,1.1)]+[(x,z+s*(h+.045),.055,.11) for x,h,w,z in OUT[14:-1:5]]+[(5.72,ZB+s*.56,.05,.10)], 'FORGE', n=5, nom='arete')
    for x, h, w, z in OUT[13:-3:4]:
        for s in (1,-1): _face(tour([(-.01,.024),(.010,.022),(.02,.002)], M['VIF'], (x,-w*(.985 if x<4.4 else .80),z+s*h*(.86 if x<4.4 else .64)), n=14), -1)
    jante(.50, .13, .07, 'FORGE', (5.68,0,ZB), gorge=.02); import bouches; bouches.vrille(seule=True); anneau_visee(4.55, .64, .10)
    profil(lisse([(4.22,-.56),(4.85,-.54),(5.46,-.52),(5.52,-.70),(5.22,-.90),(4.65,-.95),(4.22,-.82)],5), .36, M['BOIS'], 'garde-main', bev=.10, seg=6); tress((3.55,-.20,-.72),(3.95,-.34,-.50),(4.10,-.36,-.30),(4.22,-.33,-.12), r=.032)

def bobinage():
    cuivre(4.02,5.42,.36); tour([(3.80,.20),(3.95,.26),(4.05,.40),(4.12,.40),(4.16,.30)], M['SARCELLE'], (0,0,ZC)); tour([(5.36,.30),(5.40,.42),(5.50,.42),(5.62,.26),(5.95,.20),(6.05,.27),(6.13,.27),(6.20,.12),(6.35,.04)], M['LAITON'], (0,0,ZB))

def coulee(dedans=None, arriere=None):
    """B. Le metal coule d'un bout a l'autre : six barres cerclent la roue, filent vers l'avant et se tordent en griffes."""
    dep = getattr(arriere, 'depart', None); (arriere or crosse_fondue)(); (dedans or bobinage)()
    for s in (1,-1):
        for i, yo in enumerate((-.155,0,.155)):
            a = R90*s+(-1 if s>0 else 1)*[-1,0,1][i]*pi/3; Q = dep(s, yo) if dep else []
            for k in range((3 if s > 0 else 4) if dep else 0, 9): th = math.radians(172-k*14.5); Q.append(Vector((2.75+1.385*math.cos(th), yo, .10+s*1.385*math.sin(th))))
            Q += [Vector((4.02,yo*1.6,.08+s*(.99-abs(yo)*.4))), Vector((4.55,.62*math.cos(a)*.80,ZB+s*(.735-.9*abs(yo)))), Vector((5.10,.54*math.cos(a),ZB+.54*math.sin(a)))]+[f_vrille(t/12,a) for t in range(13)]
            P = [Vector(p) for p in courbe(Q, 7)]; H = []; W = []; N_ = []
            for p in P:
                m = lissage(3.3,4.5,p.x); n1 = Vector((p.x-2.75,0,p.z-.10)).normalized(); n1 = (Vector((0,0,s)).lerp(n1, lissage(1.0,1.9,p.x)) if dep else n1).normalized(); n2 = Vector((0,p.y,p.z-ZB)); n2 = n2.normalized() if n2.length > 1e-4 else n1; N_.append((n1*(1-m)+n2*m).normalized()); t = max(0,(p.x-5.60)/1.88)
                H.append((.045+(.022*(1-lissage(1.3,2.2,p.x)) if dep else 0)+.035*lissage(3.2,5.0,p.x))*(1-min(1,t))**.7+.004); W.append((.072+.025*lissage(3.6,5.2,p.x))*(1-min(1,t))**.6+.004)
            balaye(P, N_, H, W, 'GRIFFE')
    for th in ((92,114) if dep else (100,136)):
        for s in (1,-1): c = math.radians(th); o = boite((2.75+1.41*math.cos(c),0,.10+s*1.41*math.sin(c)), (.13,.52,.13), M['NOIR'], .02, (0,-s*(c-R90),0), 'bride'); boulon(2.75+1.41*math.cos(c), -.25, .10+s*1.41*math.sin(c), .032)
    for x, R_ in ((4.98,.50),(5.62,.40)): jante(R_, .05, .05, 'LAITON', (x,0,ZB))
    eclats_bouts(f_vrille, [R90+2*pi*k/6 for k in range(6)]); [jante(R_, .045, .035, 'CUIVRE', (x,0,ZB), Matrix.Rotation(t,4,'Y') @ Matrix.Rotation(t*.8,4,'Z')) for x, R_, t in ((6.55,.40,.18),(6.92,.30,-.25))]; micro(7.40, .06)
    if not arriere: profil(lisse([(4.22,-.76),(4.75,-.58),(5.36,-.47),(5.46,-.66),(5.18,-.90),(4.62,-1.02),(4.20,-.98)],5), .36, M['BOIS'], 'garde-main', bev=.10, seg=6)
    anneau_visee(4.45, .72, .10)

def quille():
    """C. Une quille d'acajou d'un seul tenant, de l'epaule aux griffes ; la roue est encastree dedans."""
    haut = courbe([(.02,.10),(.60,.14),(1.20,-.02),(1.75,-.42),(2.75,-.66),(3.70,-.50),(4.25,-.20),(5.05,-.16),(5.62,-.16)], 7); bas = courbe([(5.66,-.46),(5.20,-.62),(4.55,-.78),(3.85,-1.20),(3.20,-1.46),(2.55,-1.48),(1.85,-1.26),(1.10,-.94),(.10,-1.02)], 7)
    o = profil([tuple(p) for p in haut]+[tuple(p) for p in bas], .72, M['BOIS'], 'quille', bev=0); coupe(o, cylindre_y(tuple(W0),1.345,.46), tour([(3.9,.40),(5.9,.52)], None, (0,0,ZB), n=64, nom='outil'), bev=.085)
    plaque_couche(0, -1.04, .12, .76); bras([(x,z-.012,.030,.375) for x, z in [(p[0],p[1]) for p in bas[1:-3:5]]], 'FORGE', n=4, nom='semelle')
    tour([(3.92,.26),(4.0,.36),(4.12,.38),(4.16,.34)], M['SARCELLE'], (0,0,ZB)); cuivre(4.10,5.00,.37); tour([(4.94,.36),(4.98,.45),(5.10,.47),(5.55,.53),(5.62,.53),(5.66,.44)], M['SARCELLE'], (0,0,ZB), n=64)
    bras([(2.75+1.39*math.cos(a),.10+1.39*math.sin(a),.05,.15) for a in (2.75,2.2,1.6,1.1)]+[(3.95,.93,.09,.16),(4.55,.66,.10,.16),(5.15,.60,.08,.15),(5.70,.60,.06,.13)], 'FORGE', n=8, nom='arete')
    for x, z, R_ in ((4.62,-.06,.66),(5.34,-.03,.62)): o = jante(R_, .05, .07, 'FORGE', (x,0,z)); boulon(x, -R_-.02, z, .04)
    for x, z in ((1.95,-.72),(3.55,-.74),(2.75,-1.33),(1.45,-.55),(4.02,-.62)): tour([(0,.062),(.02,.058),(.035,.02)], M['LAITON'], (x,-.36,z), 'Y', 24); vis(x,-.375,z,M['VIF'],M['VIDE'],.032)
    import bouches; bouches.vrille(seule=True); anneau_visee(4.45, .72, .10); tress((3.62,-.19,.66),(3.90,-.36,.48),(4.02,-.42,.28),(4.10,-.38,.14), r=.032)

def corne():
    """D. Plus de milieu : la vrille pousse directement sur la jante, large et plate au depart, ronde ensuite, comme une corne."""
    crosse_fondue(); cl = [(0,.24,1.10),(.30,.66,.96),(.58,.74,.76),(.80,.44,.44),(.93,.16,.16),(1.0,.035,.035)]
    def f(t, k):
        t = min(1,t); ry, rz = interp(cl, t); s = 1 if k < 3 else -1; i = k%3-1; a0 = s*R90-s*i*.50; a1 = s*R90-s*i*pi/3; a = a0+(a1-a0)*lissage(0,.35,t)+3.5*t**2.1; return Vector((3.42+3.95*t, ry*math.cos(a), .10-.05*t+rz*math.sin(a)))
    for k in range(6):
        s = 1 if k < 3 else -1; y0 = f(0,k).y; av = [Vector((2.75+1.375*math.cos(b), y0, .10+s*1.375*math.sin(b))) for b in (2.0,1.7,1.4,1.2)]
        P = [Vector(p) for p in courbe(av+[f(t/22,k)+Vector((0,0,s*.10*(1-lissage(0,.12,t/22)))) for t in range(23)], 5)]; H = []; W = []; N_ = []
        for p in P: m = lissage(3.2,4.4,p.x); n1 = Vector((p.x-2.75,0,p.z-.10)).normalized(); n2 = Vector((0,p.y,p.z-.06)).normalized(); N_.append((n1*(1-m)+n2*m).normalized()); t = min(1,max(0,(p.x-3.42)/3.95)); H.append((.045+.045*lissage(3.0,4.3,p.x))*(1-t)**.60+.004); W.append((.070+.085*lissage(3.2,4.6,p.x))*(1-t)**.60+.004)
        balaye(P, N_, H, W, 'GRIFFE')
    for s in (1,-1):
        for b in (1.95,1.18): boite((2.75+1.40*math.cos(b),0,.10+s*1.40*math.sin(b)), (.15,.56,.16), M['NOIR'], .02, (0,-s*(b-R90),0), 'bride'); boulon(2.75+1.40*math.cos(b), -.27, .10+s*1.40*math.sin(b), .036)
    tour([(3.90,.30),(4.02,.36),(4.10,.44),(4.20,.44),(4.24,.36)], M['SARCELLE'], (0,0,ZC)); cuivre(4.18,5.12,.36); tour([(5.06,.36),(5.10,.44),(5.20,.44),(5.42,.26),(5.80,.17),(5.88,.24),(5.96,.24),(6.02,.12),(6.25,.03)], M['LAITON'], (0,0,ZC))
    for x, R_, t in ((5.75,.42,.18),(6.35,.32,-.25)): jante(R_, .05, .038, 'CUIVRE', (x,0,ZB), Matrix.Rotation(t,4,'Y') @ Matrix.Rotation(t*.8,4,'Z'))
    rd = random.Random(3)
    for k in range(6):
        for j in range(3): t = rd.uniform(.66,.93); p = f(t,k); o = Vector((0,p.y,p.z-ZB)).normalized(); d = (f(t+.02,k)-p).normalized(); pointe(p+o*.02, d+o*rd.uniform(.5,1.1), rd.uniform(.10,.18), .024, 'VIF', 4)
    micro(7.28, .06); anneau_visee(3.30, 1.36, .10); profil([(3.30,-1.06),(3.78,-.82),(4.24,-.74),(4.30,-.90),(4.22,-1.06),(3.50,-1.22)], .30, M['NOIR'], 'support', bev=.03); poignee(3.92, -1.0)
