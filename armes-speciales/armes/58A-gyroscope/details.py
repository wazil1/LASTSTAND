# Partie 7 : quatre jeux de petits details. Volontairement petits : la roue et le trou noir restent la vedette.
from gyro import *
from gyro import _face, _ecrit
FACE = -.203          # face visible de la jante sarcelle (rayon 1.12 a 1.32 autour de (2.75, .10))

def sur_jante(a, r=1.22): a = math.radians(a); return 2.75+r*math.cos(a), .10+r*math.sin(a)
def gravure(p, q, e=.015):
    """Coup de couteau dans la peinture : un trait de metal nu borde de noir."""
    a, b = Vector((p[0],FACE,p[1])), Vector((q[0],FACE,q[1])); m = (a+b)/2; L = (b-a).length; t = math.atan2(b.z-a.z, b.x-a.x)
    boite(m, (L+.012,.006,e*2.1), M['VIDE'], .001, (0,-t,0), 'entaille'); boite(m-Vector((0,.0025,0)), (L,.006,e), M['VIF'], .001, (0,-t,0), 'entaille')

def marques():
    """A. Les victimes comptees au couteau sur la jante, une plaque emaillee de danger."""
    rd = random.Random(3)
    for g_ in range(4):
        a0 = 166-g_*14.5; n = 5 if g_ < 3 else 3
        for k in range(min(4,n)): a = a0-k*2.3+rd.uniform(-.3,.3); gravure(sur_jante(a+rd.uniform(-.5,.5),1.150+rd.uniform(-.01,.01)), sur_jante(a+rd.uniform(-.5,.5),1.285+rd.uniform(-.012,.008)))
        if n == 5: gravure(sur_jante(a0+1.6,1.165), sur_jante(a0-8.6,1.275))
    x, z = sur_jante(-90, 1.225); y = FACE-.052          # en avant des boulons de la jante
    boite((x,y,z), (.96,.020,.235), M['CREME'], .012, nom='plaque emaillee'); boite((x,y-.007,z), (.915,.012,.190), M['EMAILR'], .006); boite((x,y-.010,z), (.890,.012,.165), M['CREME'], .005); _ecrit('DANGER DE MORT', (x,y-.0175,z), .098, M['EMAILR'])
    for s in (-1,1): tige((x+s*.445,FACE+.02,z),(x+s*.445,y-.018,z), .020, 'LAITON', 16)

def epines():
    """B. Une crete d'epines sur la barre du haut, couchees vers l'arriere."""
    C = courbe([(3.42,1.30),(4.02,1.10),(4.55,.86),(5.05,.69),(5.45,.64)], 6); n = 8
    for k in range(n):
        i = 1+int(k*(len(C)-4)/(n-1)); p, q = Vector(C[i]), Vector(C[i+1]); t = (q-p).normalized(); no = Vector((-t.y,t.x)); d = no*.80-t*.62; L = .30-.018*k; b = .066-.004*k
        pointe((p.x,0,p.y+.01), (d.x,0,d.y), L, b, 'VIF', 4); tour([(-.012,b*1.9),(.02,b*1.7),(.03,b)], M['NOIR'], (p.x,0,p.y), n=20).rotation_euler = (0,-math.atan2(no.y,no.x),0)

def trophees():
    """C. Un bout de barbele sur la garde, un jeton de metro et une dent pendus au talon."""
    C = [Vector((x,0,z)) for x, z in courbe([(2.40,-2.87),(2.72,-2.80),(3.42,-2.36),(3.92,-1.76),(4.05,-1.46)], 14)]; P = []
    for i, p in enumerate(C):
        t = (C[min(i+1,len(C)-1)]-C[max(0,i-1)]).normalized(); no = Vector((-t.z,0,t.x)); a = i*.62; P.append(p+no*.095*math.sin(a)+Vector((0,.175*math.cos(a),0)))
    for dph in (0,.012): cable([p+Vector((dph,dph,-dph)) for p in P], .012, M['ACIER'], nom='barbele', res=5)
    rd = random.Random(2)
    for i in range(3, len(P)-2, 5):
        d = (P[i]-C[i]).normalized(); t = (P[i+1]-P[i]).normalized(); tore(.022, .010, M['ACIER'], P[i])
        for s in (-1,1): pointe(P[i], d+t*s*1.0+Vector((0,rd.uniform(-.3,.3),0)), .115, .013, 'VIF', 5)
    a = Vector((1.20,-.06,-2.78)); tore(.055, .014, M['VIF'], a, (0,0,R90)); chaine(a-Vector((0,0,.05)), a-Vector((-.02,0,.50)), 0, .0155, .95); j = a-Vector((-.02,.02,.66))
    _face(tour([(0,.135),(.012,.145),(.030,.145),(.042,.135)], M['LAITON'], j, n=48, nom='jeton'), -1); _face(tour([(.040,.112),(.046,.112)], M['BRONZE'], j, n=48), -1); _ecrit('58', (j.x,j.y-.050,j.z), .150, M['CREME'], prof=.005)
    q = a+Vector((.10,-.02,-.24)); cable([a-Vector((0,0,.22)), q], .008, M['VIF']); cable([q, q+Vector((.02,0,-.10)), q+Vector((.005,0,-.20)), q+Vector((-.045,0,-.29))], .044, M['CERAM'], [.95,1,.62,.05], 'dent')

def compteur():
    """D. Un petit compteur de victimes a rouleaux sur la bride du verin, un voyant rouge qui s'allume quand c'est pret."""
    x, y, z = 4.16, -.285, -1.02; boite((x,y,z), (.60,.13,.27), M['NOIR'], .03, nom='compteur'); boite((x,y-.062,z), (.50,.02,.18), M['LAITON'], .012); boite((x,y-.068,z), (.455,.02,.14), M['VIDE'], .008)
    for k, c in enumerate('058'):
        q = x+(k-1)*.148; tour([(-.066,.092),(.066,.092)], M['CREME'], (q,y+.004,z), n=48, nom='rouleau'); _ecrit(c, (q,y-.0895,z), .115, M['VIDE'] if k < 2 else M['EMAILR'])
    for sx in (-1,1):
        for sz in (-1,1): vis(x+sx*.272, y-.062, z+sz*.108, M['VIF'], M['VIDE'], .017)
    vx, vz = sur_jante(202, 1.40); 
    boite((vx,-.225,vz), (.17,.07,.17), M['NOIR'], .03, (0,.4,0)); voyant(vx, -.26, vz, M['ALERTE'], .046); l = bpy.data.lights.new('alerte','POINT'); l.energy = .6; l.color = (1,.05,.02); l.shadow_soft_size = .04; o = bpy.data.objects.new('alerte', l); bpy.context.scene.collection.objects.link(o); o.location = (vx,-.42,vz)
def teintes(): M['EMAILR'] = simple('email rouge', (.36,.018,.012), .22); M['ALERTE'] = simple('alerte', (.6,.02,.01), .15, 0, (1,.012,.004), 2.2)
