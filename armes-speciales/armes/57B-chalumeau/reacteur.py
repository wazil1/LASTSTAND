# 57B, nouvelle base (demande du 26/12/2026) : un reacteur a coque ronde, tous les elements encastres. Vues rA, rB, rC, rD (+ suffixe 2 : trois quarts avant).
from silhouettes import *
from textures import _ecrit, _face
from bouches import oriente, bec, chaud

# ---------- coque ronde et encastrements ----------
class Coque:
    """Coque lissee entre des stations (x, centre z, demi-largeur, demi-hauteur). a = 0 vers +Y, pi vers la camera, pi/2 en haut."""
    def __init__(s, st, mat, n=2.25, rainures=(), na=112):
        s.d = courbe(st, 12); s.n = n; X = [(p[0], 1.) for p in s.d]
        for r in rainures: X = [q for q in X if abs(q[0]-r) > .02]+[(r-.014,1.),(r-.008,.978),(r+.008,.978),(r+.014,1.)]
        X.sort(); bm = bmesh.new(); V_ = [[bm.verts.new(s.pt(x, 2*pi*k/na, 0, e)) for k in range(na)] for x, e in X]
        for A, B in zip(V_, V_[1:]):
            for k in range(na): bm.faces.new((A[k], A[(k+1)%na], B[(k+1)%na], B[k]))
        bm.faces.new(V_[0]); bm.faces.new(V_[-1]); s.o = depuis_bm(bm, 'coque', M[mat])
    def st(s, x):
        x = min(max(x, s.d[0][0]), s.d[-1][0])
        for p, q in zip(s.d, s.d[1:]):
            if x <= q[0]: t = (x-p[0])/max(1e-6, q[0]-p[0]); return [a+(b-a)*t for a, b in zip(p, q)]
        return s.d[-1]
    def pt(s, x, a, d=0, e=1.):
        _, zc, ry, rz = s.st(x); f = lambda v: math.copysign(abs(v)**(2/s.n), v); y, h = e*ry*f(math.cos(a)), e*rz*f(math.sin(a))
        if d: u = Vector((0, y/ry**2, h/rz**2)).normalized(); y += u.y*d; h += u.z*d
        return (x, y, zc+h)
    def normale(s, x, a): p, q = Vector(s.pt(x, a)), Vector(s.pt(x, a, .05)); return (q-p).normalized()
    def couper(s, outils, joint=.02, mat='ACIER'):
        """Creuse les logements ; le fond prend la matiere de l'outil, un jonc suit le bord."""
        for o in outils: m = s.o.modifiers.new('trou','BOOLEAN'); m.operation = 'DIFFERENCE'; m.solver = 'EXACT'; m.object = o; m.material_mode = 'TRANSFER'
        bpy.context.view_layer.update(); me = bpy.data.meshes.new_from_object(s.o.evaluated_get(bpy.context.evaluated_depsgraph_get())); s.o.modifiers.clear(); s.o.data = me
        for o in outils: bpy.data.objects.remove(o)
        for p in me.polygons: p.use_smooth = True
        me.set_sharp_from_angle(angle=math.radians(32))
        bm = bmesh.new(); bm.from_mesh(me); E = {}
        for e in bm.edges:
            if len({f.material_index for f in e.link_faces} | {0}) > 1 and any(f.material_index == 0 for f in e.link_faces):
                for a, b in (tuple(e.verts), tuple(e.verts)[::-1]): E.setdefault(a.index, []).append(b.index)
        bm.verts.ensure_lookup_table(); vus = set()
        for d in E:
            if d in vus: continue
            L = [d]; vus.add(d)
            while True:
                q = [v for v in E[L[-1]] if v not in vus]
                if not q: break
                L.append(q[0]); vus.add(q[0])
            if len(L) < 6 or not joint: continue
            P = [bm.verts[i].co.copy() for i in L]; R = [P[0]]
            for p in P[1:]:
                if (p-R[-1]).length > .02: R.append(p)
            cu = bpy.data.curves.new('jonc','CURVE'); cu.dimensions = '3D'; cu.bevel_depth = joint; cu.bevel_resolution = 4; sp = cu.splines.new('POLY'); sp.points.add(len(R)-1); sp.use_cyclic_u = True
            for k, p in enumerate(R): sp.points[k].co = (*p, 1)
            o = bpy.data.objects.new('jonc', cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(M[mat])
        bm.free()
    def rivets(s, x, a0, a1, n, r=.026, mat='ACIER'):
        for k in range(n): a = a0+(a1-a0)*k/max(1,n-1); oriente(tour([(-.02,r),(.006,r*.95),(.014,r*.6),(.018,.002)], M[mat], s.pt(x,a), n=12, nom='rivet'), s.normale(x,a))
    def bande(s, x0, x1, mat, d=.010, a0=0, a1=2*pi):
        n = 96; bm = bmesh.new(); X = [x0+(x1-x0)*k/8 for k in range(9)]; V_ = [[bm.verts.new(s.pt(x, a0+(a1-a0)*k/n, d)) for k in range(n+1)] for x in X]
        for A, B in zip(V_, V_[1:]):
            for k in range(n): bm.faces.new((A[k], A[k+1], B[k+1], B[k]))
        o = depuis_bm(bm, 'bande', M[mat]); q = o.modifiers.new('ep','SOLIDIFY'); q.thickness = .012; q.offset = 0; return o
    def arceau(s, x, a0, a1, r=.045, mat='NOIR', d=.0): return cable([s.pt(x, a0+(a1-a0)*k/14, d) for k in range(15)], r, M[mat], nom='arceau')

def creux_bouteille(x0, x1, r, y, z, mat='FER'):
    return tour([(x0-.20,.06),(x0-.17,r*.75),(x0-.08,r+.05),(x1-.05,r+.05),(x1+.22,r*.80),(x1+.46,r*.72),(x1+.52,.10)], M[mat], (0,y,z), n=48, nom='outil')
def creux_boite(c, t, mat='FER', b=.08, rot=(0,0,0)): o = boite(c, t, M[mat], b, rot, 'outil'); o.modifiers['b'].segments = 5; return o
def creux_rond(x, y, z, r, p=.14, mat='FER'): return tour([(-p,r),(.6,r)], M[mat], (x,y,z), 'Y', n=48, nom='outil')
def bouteille_encastree(x0, x1, r, y, z, mat, txt, t, coul): bouteille(x0, x1, r, y, z, mat, txt, t, enc='SARCELLE' if mat == 'CREME' else 'CREME'); robinet(x1+.14, y, z, coul, r*.42)
def tuyere(x, z, R, L=.75, n=14, k0=.80, mat='PETALE'):
    """Tuyere a volets qui se chevauchent, bulbe central brulant, couronne de dards bleus."""
    tour([(-.10,R*1.02),(-.06,R*1.10),(.08,R*1.10),(.12,R*1.02)], M['NOIR'], (x,0,z), n=72, nom='bride')
    for k in range(n):
        a, dr = 2*pi*k/n, .034 if k%2 else 0; bm = bmesh.new(); W = 2*pi/n*.62; g = []
        for i in range(9):
            u = i/8; r = R*(1.0+(.10*math.sin(pi*min(1,u*1.3)) if u < .77 else 0)*.5-(1-k0)*u*u)+dr; w = W*(1-.16*u); g.append([bm.verts.new((x+.06+L*u, r*math.cos(a+w*j/5), z+r*math.sin(a+w*j/5))) for j in range(-5,6)])
        for A, B in zip(g, g[1:]):
            for j in range(10): bm.faces.new((A[j], A[j+1], B[j+1], B[j]))
        o = depuis_bm(bm, 'volet', M[mat]); q = o.modifiers.new('ep','SOLIDIFY'); q.thickness = .03; q.offset = -1; b = o.modifiers.new('b','BEVEL'); b.width = .007; b.segments = 2; b.limit_method = 'ANGLE'
        if k%2: v = Vector((0,math.cos(a),math.sin(a))); oriente(tour([(-.02,.024),(.02,.022),(.03,.01)], M['VIF'], Vector((x+.16,0,z))+v*(R*1.02+.03), n=12, nom='rivet'), v)
    tube(x-.02, x+L*.70, R*.84, .03, M['CHAUD'], 0, z); tour([(x-.02,R*.84),(x+.0,R*.84)], M['FLASH'], (0,0,z))
    tour(courbe([(-.05,R*.40),(.12,R*.46),(.34,R*.36),(L*.98,.006)]), M['CHAUD'], (x,0,z), n=48, nom='bulbe')
    for k in range(8): t = 2*pi*k/8; bec((x+.10, R*.62*math.cos(t), z+R*.62*math.sin(t)), (1,0,0), R*.13, .22, .30)
def pied(c, x, l=.62, mat='FER'):
    """Socle fondu dans la coque, sous une poignee."""
    p = c.pt(x, 3*pi/2); sphere(1, (x,0,p[2]+.05), M[mat], (l/2+.12,.27,.17), 'socle'); return p[2]
def poignee_avant(c, x, L=.80):
    z = pied(c, x, .40); deplacer(lambda: manche(0, L, .15), Matrix.Translation((x,0,z-.02)) @ Matrix.Rotation(pi/2-.12, 4, 'Y'))
def pistolet_fondu(c, x): z = pied(c, x+.28, .80); pistolet(x, z+.02)
def talon(c, x, mat='CUIR'):
    _, zc, ry, rz = c.st(x); sphere(1, (x+.02,0,zc), M[mat], (.17,ry*1.06,rz*1.06), 'talon'); tore(1, .03, M['LAITON'], (0,0,0)).matrix_world = Matrix.Translation((x+.07,0,zc)) @ Matrix.Diagonal((1,ry*1.02,rz*1.02,1))
def cadran(c, x, a, r=.20, ang=2.3):
    """Manometre noye dans la coque : ne depasse que du cerclage."""
    p = c.pt(x, a); manometre(x, p[1]+.10, p[2], r, ang); return creux_rond(x, p[1]+.12, p[2], r*1.14, .06)

# ---------- A : l'obus (nacelle de Jumo 004) ----------
def rA():
    c = Coque([(.15,.02,.24,.36),(.55,.03,.34,.45),(1.7,.10,.50,.60),(3.2,.14,.70,.78),(4.5,.14,.71,.78),(5.4,.13,.62,.66),(6.0,.12,.52,.54)], 'SARCELLE', rainures=(1.42,4.72,5.80))
    outils = [creux_bouteille(1.72,3.52,.23,-.45,.45), creux_bouteille(2.95,4.12,.26,-.53,-.19), creux_boite((.98,0,.0),(.62,3,.34),'FER',.15), cadran(c, 5.02, pi-.05, .21)]+[creux_boite((5.42+k*.13,-.66,.14),(.055,.34,.58),'BRAISE',.025) for k in range(3)]
    c.couper(outils); bouteille_encastree(1.72,3.52,.23,-.45,.45,'CREME','OXYGÈNE',.22,'SARCELLE'); bouteille_encastree(2.95,4.12,.26,-.53,-.19,'BRIQUE','57',.32,'BRIQUE')
    c.bande(5.84, 5.97, 'DANGER'); [c.rivets(x, pi*.55, pi*1.45, 11) for x in (1.36,4.66)]; tuyere(6.02, .12, .53, .85); talon(c, .15); pistolet_fondu(c, 1.75); poignee_avant(c, 4.55)
    profil(lisse([(2.2,.70),(2.6,.98),(3.6,1.14),(4.3,1.10),(4.5,.90)],8), .10, M['SARCELLE'], 'derive', bev=.04)

# ---------- B : le barillet (reacteur Whittle) ----------
def rB():
    c = Coque([(.15,.02,.24,.36),(.65,.03,.32,.43),(1.5,.08,.46,.54),(2.15,.12,.76,.78),(2.55,.12,.93,.93),(4.55,.12,.93,.93),(5.05,.12,.78,.78),(5.55,.12,.58,.58),(5.85,.12,.53,.53)], 'CREME', rainures=(1.30,2.36,4.86))
    N = 10; A = [2*pi*k/N+pi for k in range(N)]; R = .83; P_ = lambda a, r: (r*math.cos(a), .12+r*math.sin(a))
    outils = [tour([(2.52,.08),(2.58,.20),(2.70,.246),(4.45,.246),(4.62,.20),(4.70,.08)], M['FER'], (0,*P_(a,R)), n=40, nom='outil') for a in A]+[creux_boite((.98,0,.01),(.56,3,.32),'FER',.14), cadran(c, 1.78, pi-.10, .19)]
    c.couper(outils)
    for k, a in enumerate(A):
        y, z = P_(a,R); mt = ('SARCELLE','BRIQUE')[k%2]; tour([(2.60,.10),(2.66,.18),(2.76,.225),(4.30,.225),(4.46,.18),(4.54,.10)], M[mt], (0,y,z), n=48, nom='bidon'); tour([(2.92,.228),(2.94,.243),(3.02,.243),(3.04,.228)], M['NOIR'], (0,y,z)); tour([(4.02,.228),(4.04,.243),(4.12,.243),(4.14,.228)], M['NOIR'], (0,y,z))
        v = Vector((0,math.cos(a),math.sin(a))); q = Vector((3.78,y,z))+v*.215; oriente(tour([(-.03,.075),(-.03,.11),(.024,.11),(.036,.09),(.030,.075)], M['LAITON'], q, n=32, ferme=True), v); oriente(tour([(-.02,.078),(.014,.078),(.024,.05)], M['BRAISE'], q, n=28, nom='hublot'), v)
        cable([(4.48,*P_(a,R)),(4.72,*P_(a,R+.05)),(5.05,*P_(a,.80)),(5.42,*P_(a,.62)),(5.72,*P_(a,.54))], .075, M['CUIVRE'], nom='coude'); tour([(-.05,.115),(.05,.115)], M['LAITON'], (4.56,y,z), n=6)
    y, z = P_(A[0],R); texte('57', (3.32, y-.215, z), .26, M['CREME'], .02)
    tour([(5.62,.60),(5.66,.65),(5.80,.65),(5.84,.60)], M['LAITON'], (0,0,.12), n=72); tuyere(5.92, .12, .53, .75); talon(c, .15); c.rivets(1.24, pi*.55, pi*1.45, 9); pistolet_fondu(c, 1.12); poignee_avant(c, 3.55, .78)

# ---------- C : l'escargot (compresseur centrifuge) ----------
def rC():
    c = Coque([(.15,.42,.24,.36),(.6,.44,.34,.44),(1.6,.50,.45,.50),(2.8,.58,.52,.52),(4.2,.62,.55,.54),(5.3,.62,.53,.53),(5.85,.62,.50,.50)], 'SARCELLE', rainures=(1.30,4.40,5.62))
    outils = [creux_bouteille(1.55,2.72,.20,-.36,.64), creux_bouteille(4.55,5.10,.17,-.42,.48), creux_boite((.94,0,.43),(.56,3,.32),'FER',.14), cadran(c, 3.50, pi-.62, .17)]
    c.couper(outils); bouteille_encastree(1.55,2.72,.20,-.36,.64,'CREME','OXYGÈNE',.17,'SARCELLE'); bouteille_encastree(4.55,5.10,.17,-.42,.48,'BRIQUE','57',.18,'BRIQUE')
    C = Vector((3.62,0,-.12)); pts, ray = [], []; T = 26
    for k in range(T+1): u = k/T; h = -2*pi*1.05*(1-u); R = .46+.42*u; pts.append((C.x+R*math.sin(h), 0, C.z+R*math.cos(h))); ray.append(.20+.24*u)
    pts += [(4.05,0,.68),(4.6,0,.62)]; ray += [.45,.44]; cable(pts, 1., M['MARTELE'], ray, 'volute', res=6)
    for k in range(5, T, 3):                                # brides boulonnees autour de la volute
        p, q = Vector(pts[k]), Vector(pts[k+1]); d = (q-p).normalized(); oriente(tour([(-.025,ray[k]*1.0),(-.025,ray[k]*1.09),(.025,ray[k]*1.09),(.025,ray[k]*1.0)], M['LAITON'], p, ferme=True, n=56, nom='bride'), d)
    def ouie():
        tour([(-.42,.62),(.46,.62),(.50,.58)], M['MARTELE'], n=72, nom='moyeu'); tour([(.36,.50),(.42,.68),(.52,.72),(.60,.68),(.60,.54)], M['LAITON'], ferme=True, n=72, nom='levre'); tour([(.40,.53),(.505,.53)], M['VIDE'])
        for k in range(16):
            o = boite((0,0,.30), (.02,.13,.36), M['VIF'], .006, nom='aube'); o.matrix_world = Matrix.Translation((.56,0,0)) @ Matrix.Rotation(2*pi*k/16, 4, 'X') @ Matrix.Translation((0,0,.29)) @ Matrix.Rotation(.75, 4, 'Z')
        tour(courbe([(.50,.18),(.62,.17),(.76,.10),(.83,.004)]), M['BRIQUE'], n=40, nom='ogive')
        for k in range(12): t = 2*pi*k/12; tour([(.50,.03),(.545,.028)], M['VIF'], (.08,.62*math.cos(t),.62*math.sin(t)), n=6)
    deplacer(ouie, Matrix.Translation(C) @ Matrix.Rotation(-pi/2, 4, 'Z')); tuyere(5.90, .62, .50, .80); talon(c, .15); c.rivets(1.24, pi*.55, pi*1.45, 9); pistolet_fondu(c, 1.18); poignee_avant(c, 5.10, .80)

# ---------- D : l'ecorche (reacteur de musee) ----------
def rD():
    c = Coque([(.15,.02,.24,.36),(.6,.03,.35,.46),(1.5,.10,.58,.66),(2.4,.14,.76,.82),(4.6,.14,.78,.84),(5.4,.13,.66,.68),(5.95,.12,.54,.55)], 'ACIER', rainures=(1.30,5.30))
    outils = [creux_boite((3.42,-1.0,.16),(3.05,2.1,.98),'FER',.20), creux_bouteille(1.95,3.75,.19,-.20,.86), creux_bouteille(3.62,4.72,.18,-.24,-.60), creux_boite((.96,0,.0),(.58,3,.34),'FER',.15), cadran(c, 5.60, pi-.05, .16)]
    c.couper(outils, .035, 'LAITON'); bouteille_encastree(1.95,3.75,.19,-.20,.86,'SARCELLE','OXYGÈNE',.17,'SARCELLE'); bouteille_encastree(3.62,4.72,.18,-.24,-.60,'BRIQUE','57',.20,'BRIQUE')
    tour([(1.95,.13),(4.95,.13)], M['VIF'], (0,0,.14), nom='arbre')
    for k in range(6):
        x = 2.16+k*.20; r = .66-.022*k; tour([(-.05,.34),(.05,.34)], M['SARCELLE' if k%2 else 'CREME'], (x,0,.14), n=64, nom='disque')
        for j in range(26): o = boite((0,0,0), (.014,.075,r-.30), M['VIF'], .004, nom='aube'); o.matrix_world = Matrix.Translation((x,0,.14)) @ Matrix.Rotation(2*pi*j/26, 4, 'X') @ Matrix.Translation((0,0,.30+(r-.30)/2)) @ Matrix.Rotation(.6, 4, 'Z')
    for a in (pi-.92, pi-.02, pi+.82):
        y, z = .44*math.cos(a), .14+.44*math.sin(a); tour(courbe([(3.38,.07),(3.50,.13),(3.68,.17),(4.25,.17),(4.45,.12)]), M['BRAISE'], (0,y,z), n=40, nom='feu'); ecran(3.52, 4.38, .205, 'CUIVRE', 7, 5, .018, y, z); tour([(3.30,.07),(3.40,.16),(3.52,.215)], M['LAITON'], (0,y,z), n=40)
    for k in range(2):
        x = 4.60+k*.22; tour([(-.05,.36),(.05,.36)], M['BRULE'], (x,0,.14), n=64)
        for j in range(30): o = boite((0,0,0), (.016,.085,.34), M['CHAUD'], .004, nom='ailette'); o.matrix_world = Matrix.Translation((x,0,.14)) @ Matrix.Rotation(2*pi*j/30, 4, 'X') @ Matrix.Translation((0,0,.50)) @ Matrix.Rotation(-.6, 4, 'Z')
    for x in (3.34,4.47): c.arceau(x, pi-.80, pi+.72, .042, 'BRIQUE', -.03)
    c.bande(5.34, 5.40, 'BRIQUE'); tuyere(6.0, .12, .54, .82); talon(c, .15); c.rivets(1.24, pi*.55, pi*1.45, 11); c.rivets(5.12, pi*.60, pi*1.40, 9); pistolet_fondu(c, 1.22); poignee_avant(c, 3.05, .78)

NOMS = dict(rA=rA, rB=rB, rC=rC, rD=rD)
def construire(n):
    mat57(); M['ACIER'] = brosse('tole de reacteur', (.30,.305,.30), .36, rouille=.55); M['FER'] = fonte('logement', (.05,.05,.052), rouille=.5); M['CREME'] = peinture('email creme', (.44,.38,.25), (.22,.20,.15), rouille=.9)
    M['MARTELE'] = patine('cuivre martele', (.40,.15,.07), .25, 8, nu=(.85,.5,.32)); M['PETALE'] = chaud(brosse('volets', (.20,.185,.17), .36, rouille=.6), 6.42, 7.05, 1.3); M['CHAUD'] = chaud(fonte('metal chaud', (.07,.06,.055)), 4.3, 6.7, 4); M['BRAISE'] = lum('braise', FEU, 4)
    NOMS[n]()
