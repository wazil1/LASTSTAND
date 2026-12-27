# Partie 3 du Croc : la bouche. Quatre propositions (A machoire, B tromblon, C hachoir, D canons eclates).
from textures import *
from glaces import glace_vraie, cristal, lampe, GL
Z1, Z2, ZM = .26, -.17, .045          # axes des deux canons et milieu

def anneau(w, h, n=3., N=64):
    f = lambda c, p: math.copysign(abs(c)**p, c)
    return [(w*f(math.cos(2*pi*k/N), 2/n), h*f(math.sin(2*pi*k/N), 2/n)) for k in range(N)]
def gaine(sec, mat, z=ZM, ferme=False, nom='gaine', bev=0):
    """Volume a section ovale le long de X : sec = [(x, demi-largeur, demi-hauteur, exposant)]."""
    bm = bmesh.new(); an = [[bm.verts.new((x, y, z+q)) for y, q in anneau(w, h, n)] for x, w, h, n in sec]; m = len(an)
    for i in range(m if ferme else m-1):
        A, C = an[i], an[(i+1)%m]
        for k in range(64): bm.faces.new((A[k], A[(k+1)%64], C[(k+1)%64], C[k]))
    if not ferme: bm.faces.new(an[0]); bm.faces.new(an[-1])
    return depuis_bm(bm, nom, mat, bev, 2)
def percer(o, trous):
    """trous = [(x0, x1, y, z, rayon)] : perce des ames le long de X."""
    bm = bmesh.new()
    for x0, x1, y, z, r in trous:
        a, b = ([bm.verts.new((x, y+r*math.cos(2*pi*k/40), z+r*math.sin(2*pi*k/40))) for k in range(40)] for x in (x0, x1))
        for k in range(40): bm.faces.new((a[k], a[(k+1)%40], b[(k+1)%40], b[k]))
        bm.faces.new(a); bm.faces.new(b)
    c = depuis_bm(bm, 'foret', M['VIDE']); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(c.evaluated_get(dg)); bpy.data.objects.remove(c)
    c = bpy.data.objects.new('foret', me); q = bpy.data.collections.get('foret') or bpy.data.collections.new('foret'); q.objects.link(c)
    m = o.modifiers.new('percage', 'BOOLEAN'); m.operation = 'DIFFERENCE'; m.object = c; m.solver = 'EXACT'; o.modifiers.move(len(o.modifiers)-1, 0); return o
AMES = [(6.0, 7.4, 0, Z1, .166), (6.0, 7.4, 0, Z2, .166)]      # plus large que l'interieur du canon (.150) : pas de surfaces confondues
def ames():
    """Fond des canons : lueur froide, tres loin dans le noir."""
    L = lum('froid au fond', (.06,.40,1), 1.1)
    for z in (Z1, Z2): disque(5.75, .148, L, z=z); lampe((5.98,0,z), .7, .04)

def croc_dent(p, out, L, r, mat='POINTE', rentre=-.01):
    """Dent courbe : part vers l'exterieur puis revient vers l'ame."""
    p = Vector(p); o = Vector((0, *out)).normalized(); X = Vector((1,0,0))
    return cable([p-X*.05, p+X*L*.35+o*L*.20, p+X*L*.75+o*L*.12, p+X*L-o*rentre], r, M[mat], [1,.92,.5,.03], 'dent courbe', res=12)

def bouche_A(F):
    """La machoire : bloc d'acier forge autour des deux ames, huit crocs qui se referment."""
    o = gaine([(6.20,.24,.45,3),(6.26,.30,.52,3),(6.56,.34,.56,3),(6.66,.33,.55,3),(6.70,.29,.50,3)], F, nom='machoire', bev=.01); percer(o, AMES)
    for z in (Z1, Z2): tour([(6.60,.145),(6.60,.190),(6.73,.186),(6.745,.172),(6.745,.145)], M['VIF'], (0,0,z), ferme=True, nom='levre')
    for a, L, r in ((90,.42,.068),(52,.36,.058),(128,.36,.058),(270,.42,.068),(232,.36,.058),(308,.36,.058),(4,.24,.044),(176,.24,.044)):
        a = math.radians(a); y, q = .255*math.cos(a), .455*math.sin(a); croc_dent((6.68, y, ZM+q), (y, q), L, r); tour([(6.665,r*1.5),(6.70,r*1.45),(6.725,r*1.1)], M['NOIR'], (0,y,ZM+q), n=20, nom='gencive')
    for s in (-1,1):
        for x, z in ((6.36,.42),(6.36,-.33)): boulon(x, s*.30, z, .042, L=.015)
    gaine([(6.30,.32,.54,3),(6.315,.345,.565,3),(6.375,.35,.57,3),(6.39,.33,.55,3)], M['NOIR'], nom='frette')

def bouche_B(F):
    """Le tromblon : une seule gueule evasee en laiton, les deux ames au fond."""
    q = [(6.05,.235,.44,3.4),(6.15,.26,.47,3.2),(6.35,.28,.49,3.),(6.55,.31,.505,2.8),(6.70,.36,.53,2.6),(6.82,.44,.565,2.5)]
    r = [(6.835,.475,.60,2.4),(6.87,.485,.61,2.4),(6.895,.465,.59,2.4),(6.89,.43,.555,2.4)]+[(x+.01,w-.05,h-.05,n) for x, w, h, n in reversed(q[2:])]
    gaine(q+r, patine('laiton de gueule', (.42,.235,.07), .25, nu=(.90,.68,.34), givre=(5.6,7.6)), ferme=True, nom='gueule'); percer(gaine([(6.30,.25,.46,3),(6.40,.25,.46,3)], M['NOIR'], nom='fond'), AMES)
    for z in (Z1, Z2): tour([(6.36,.145),(6.36,.196),(6.50,.19),(6.515,.175),(6.515,.145)], M['VIF'], (0,0,z), ferme=True, nom='levre')
    gaine([(6.08,.25,.46,3.2),(6.09,.30,.51,3.2),(6.19,.31,.52,3.),(6.20,.27,.48,3.)], M['NOIR'], nom='frette')
    for a in range(0, 360, 30):
        a = math.radians(a+15); y, h = anneau(.46,.585,2.4,360)[int(math.degrees(a))%360]; pointe((6.86,y,ZM+h), (1.1,y*1.3,h*1.0), .21, .048, 'POINTE')
    for s in (-1,1): boulon(6.14, s*.29, ZM, .045, L=.015)

def bouche_C(F):
    """Le hachoir : la tete d'un hache-viande, grille percee et couteau a quatre ailes entre les ames."""
    tour([(6.12,.30),(6.20,.44),(6.30,.48),(6.31,.545),(6.35,.565),(6.62,.565),(6.66,.545),(6.66,.47),(6.60,.46),(6.12,.28)], F, (0,0,ZM), ferme=True, n=96, nom='bague')
    for k in range(14):
        a = 2*pi*k/14; boite((6.48,.575*math.cos(a),ZM+.575*math.sin(a)), (.24,.075,.075), M['NOIR'], .02, (a,0,0), 'cannelure')
    t = list(AMES)
    for R, n in ((.405,20),(.32,14)):
        for k in range(n):
            a = 2*pi*(k+.5)/n; y, z = R*math.cos(a), ZM+R*math.sin(a)
            if min(math.hypot(y, z-Z1), math.hypot(y, z-Z2)) > .205: t.append((6.4,7.,y,z,.030))
    gr = tour([(6.52,.468),(6.60,.468)], M['ACIER'], (0,0,ZM), n=96, nom='grille'); [setattr(q, 'use_smooth', False) for q in gr.data.polygons]; percer(gr, t)
    for z in (Z1, Z2): tour([(6.56,.145),(6.56,.182),(6.63,.178),(6.63,.145)], M['VIF'], (0,0,z), ferme=True, nom='levre')
    for k in range(4):
        o = lame([(0,-.045),(.12,-.055),(.40,-.075),(.455,-.02),(.40,.030),(.12,.035),(0,.045)], .035, mat='VIF'); a = pi/4+k*pi/2+.10
        o.matrix_world = Matrix.Translation((6.675,0,ZM)) @ Matrix.Rotation(a, 4, 'X') @ Matrix.Rotation(pi/2, 4, 'Z') @ Matrix.Rotation(.22, 4, 'X')
    tour([(6.60,.075),(6.72,.075),(6.74,.06)], M['NOIR'], (0,0,ZM), nom='carre'); tour([(6.73,.062),(6.80,.062),(6.82,.045)], M['LAITON'], (0,0,ZM), n=6, nom='ecrou du couteau')

def petale(z0, a, da, L, ouv, mat, x0=6.22, r0=.205):
    bm = bmesh.new(); rg = []
    for i in range(13):
        t = i/12; w = da*(1-t**2.2)*.5+.01; r = r0+ouv*t**2.2; x = x0+L*(t-.18*t**3*ouv/.3); rg.append([bm.verts.new((x, r*math.cos(a+w*u), z0+r*math.sin(a+w*u))) for u in (-1,-.5,0,.5,1)])
    for A, C in zip(rg, rg[1:]):
        for k in range(4): bm.faces.new((A[k], A[k+1], C[k+1], C[k]))
    o = depuis_bm(bm, 'petale', mat); m = o.modifiers.new('e','SOLIDIFY'); m.thickness = .040; m.offset = -1; b = o.modifiers.new('b','BEVEL'); b.width = .008; b.segments = 2; return o
def bouche_D(F):
    """Les canons eclates : l'acier a pele sous le froid, des aiguilles de glace poussent entre les lambeaux."""
    met = usee_canon(); g = glace_vraie('glace de bouche', voile=.25, dens=1.6, lueur=((6.32,0,ZM), .75, .8))
    for o in list(bpy.context.scene.objects):
        if o.name.startswith('canon') and o.type == 'MESH':
            for v in o.data.vertices:
                if v.co.x > 6.3: v.co.x = 6.24
    for z, s in ((Z1,1),(Z2,-1)):
        tour([(6.02,.215),(6.05,.245),(6.20,.245),(6.23,.215)], M['NOIR'], (0,0,z), nom='frette')
        for k in range(8):
            a = 2*pi*k/8+.2; vers = -s*math.sin(a); petale(z, a, 2*pi/8*.96, random.uniform(.58,.80)*(.68 if vers > .5 else 1), (.05 if vers > .5 else random.uniform(.20,.40)), met)
        for k in range(7):
            a = pi/2*s+random.uniform(-1.9,1.9); d = Vector((1, .50*math.cos(a), .50*math.sin(a))); cristal((6.36,.20*math.cos(a),z+.20*math.sin(a)), d, random.uniform(.34,.66), random.uniform(.035,.058), g)
    for y in (-.19,.19):
        for k in range(3): cristal((6.34,y,ZM+random.uniform(-.06,.06)), (1,y*2.4,random.uniform(-.3,.3)), random.uniform(.3,.5), .045, g)
def usee_canon(): return fonte('canon pele', (.10,.105,.115), rouille=.7, usure=1.3, nu=(.50,.50,.50), givre=(5.6,8.2))

BOUCHES = dict(A=bouche_A, B=bouche_B, C=bouche_C, D=bouche_D)
def poser(k, F): ames(); BOUCHES[k](F)
