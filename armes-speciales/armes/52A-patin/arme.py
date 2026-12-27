# 52A LE PATIN, v2 : un seul rail de l'epaule a la bouche, tout le reste est bride dessus. (v1 : arme-v1.py)
# Bouche +X, haut +Z, cote visible -Y, environ 7 unites de long.
# blender -b --factory-startup --python arme.py -- dossier largeur echantillons vues     vues : hero,d1,d2,d3
import sys, os, time, traceback; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'commun'))
from textures import *
from textures import _ecrit, _face
from armes3d import *
E = _ecrit
VOLT = (.03, .25, 1)

# ---- reperes du rail
HAUT, BAS = .62, -.24            # dessus du champignon, dessous du patin de rail
AME = .13                        # milieu de l'ame
MOT = (3.84, -.92)               # centre du moteur

def section_rail():
    '''Profil (y, z) d'un vrai rail : champignon bombe, ame mince, semelle large.'''
    d = [(.00,HAUT),(.12,HAUT-.006),(.18,HAUT-.03),(.205,HAUT-.075),(.205,HAUT-.19),(.17,HAUT-.235),(.09,HAUT-.275),(.062,HAUT-.33),
         (.058,.13),(.066,.01),(.10,-.06),(.20,-.105),(.34,-.145),(.35,-.165),(.35,BAS)]
    return d + [(-y, z) for y, z in reversed(d[1:])]

def percer(o, trous, formes=()):
    '''Trous oblongs (x, z, longueur, hauteur) a travers l'ame.'''
    for q in list(trous)+list(formes):
        if len(q) > 4: p = q
        else: x, z, l, h = q; r = h/2; p = [(x+s*(l/2-r)+r*math.cos(a), z+r*math.sin(a)) for s, a0 in ((1,-pi/2),(-1,pi/2)) for a in [a0+pi*k/12 for k in range(13)]]
        c = profil(p, .5, None, 'coupe', bev=0); c.hide_render = True; c.display_type = 'WIRE'
        m = o.modifiers.new('trou', 'BOOLEAN'); m.object = c; m.operation = 'DIFFERENCE'; m.solver = 'EXACT'
        o.modifiers.move(len(o.modifiers)-1, 0); COUPES.append(c)
COUPES = []

def rail_unique(x0, x1, trous, formes=()):
    s = section_rail(); o = profil(s, x1-x0, M['RAIL'], 'rail', bev=.010, seg=2)
    # profil extrude sur Y : on le tourne pour que la longueur soit sur X
    o.data.transform(Matrix.Rotation(R90, 4, 'Z')); o.data.transform(Matrix.Translation(((x0+x1)/2, 0, 0))); percer(o, trous, formes); return o

def arc(a, b, n=9, amp=.09, r=.016, br=2):
    '''Arc electrique : coeur blanc, gaine bleue transparente, et la lumiere qu'il jette sur le metal.'''
    a, b = Vector(a), Vector(b); p = [a.lerp(b, k/n)+(Vector([random.uniform(-1,1) for _ in range(3)])*amp*math.sin(pi*k/n)**.5 if 0 < k < n else Vector()) for k in range(n+1)]
    def fil(q, r0, ray):
        for rr, m in ((r0, M['COEUR']), (r0*3.6, M['HALO'])):
            o = cable(q, rr, m, ray, nom='arc', res=2)
            for bp in o.data.splines[0].bezier_points: bp.handle_left_type = bp.handle_right_type = 'VECTOR'
    fil(p, r, [1-.5*math.sin(pi*k/n) for k in range(n+1)])
    for _ in range(br):
        i = random.randrange(2, n-1); q = [p[i]]
        for k in range(3): q.append(q[-1]+Vector((random.uniform(-.02,.16), random.uniform(-.10,.10), random.uniform(-.13,.13))))
        fil(q, r*.5, [1,.8,.5,.15])
def lueur(p, w, r=.08, c=(.25,.5,1)):
    l = bpy.data.lights.new('lueur', 'POINT'); l.color = c; l.energy = w; l.shadow_soft_size = r
    o = bpy.data.objects.new('lueur', l); bpy.context.scene.collection.objects.link(o); o.location = p; o.visible_camera = o.visible_transmission = o.visible_glossy = False

def matieres_patin():
    matieres_pro(RAIL=fonte('rail lamine', (.105,.105,.108), nu=(.50,.49,.47), rouille=1.0, usure=1.1, coul=.45, force=.35),
        TABLE=brosse('table polie', (.46,.46,.45), .13, e=(.6,60,60), rouille=.15, usure=.4, crasse=.3),
        MACH=bleui('machoire brulee', 5.9, 7.75, (.13,.105,.09), rouille=.45), GRIP=bois('bois poli par la main', (.12,.050,.021)),
        TRAVERSE=bois('traverse goudronnee', (.070,.042,.026)), FIL=patine('fil de cuivre', (.55,.18,.075), .12), CONTACT=patine('contact cuivre', (.55,.19,.08), .25, nu=(.95,.55,.32)))
    M['BRAS'] = bleui('bras brules', 7.5, 9.1, (.13,.105,.09), rouille=.3)
    M['CORNE'] = patine('cuivre des cornes', (.50,.17,.075), .45, nu=(.95,.55,.32))
    M['COEUR'] = simple('coeur arc', (1,1,1), .5, emi=(.75,.88,1), force=14)
    g = G('halo'); t = g.t; tr = g.n('ShaderNodeBsdfTransparent'); em = g.n('ShaderNodeEmission'); em.inputs[0].default_value = (.06,.28,1,1); em.inputs[1].default_value = 5
    lw = g.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .35; f = g.op('MULTIPLY', g.op('POWER', g.op('SUBTRACT', 1., lw.outputs['Facing']), 2.2), .55)
    mx = g.n('ShaderNodeMixShader'); g.l(f, mx.inputs[0]); g.l(tr.outputs[0], mx.inputs[1]); g.l(em.outputs[0], mx.inputs[2]); g.l(mx.outputs[0], t.nodes['Material Output'].inputs[0]); M['HALO'] = g.m
    v = g.m.copy(); v.name = 'vapeur violette'; e = [n for n in v.node_tree.nodes if n.type == 'EMISSION'][0]; e.inputs[0].default_value = (.16,.12,1,1); e.inputs[1].default_value = 2.2; M['VAPEUR'] = v; b = v.copy(); b.name = 'vapeur bleue'; e = [n for n in b.node_tree.nodes if n.type == 'EMISSION'][0]; e.inputs[0].default_value = (.06,.20,1,1); e.inputs[1].default_value = 2.4; M['VAPEUR_B'] = b
    M['FILAMENT'] = simple('filament', (1,.4,.1), .5, emi=(1,.20,.02), force=16); M['PLASMA'] = lum('plasma', (.05,.28,1), 3.2); M['VEINE'] = simple('veine de foudre', (.05,.2,.6), .4, emi=(.05,.33,1), force=2.6)
    M['REFLET'] = patine('cuivre reflecteur', (.60,.22,.10), .10, nu=(.95,.55,.32))

# ---- organes
def boulon_rail(x, y, z, r=.085, a=0):
    '''Gros boulon d'eclisse : ecrou carre use, rondelle, bout filete.'''
    s = -1 if y < 0 else 1
    _face(tour([(-.01,r*1.35),(.02,r*1.35),(.028,r*1.2)], M['NOIR'], (x,y,z), n=28, nom='rondelle'), y)
    o = _face(tour([(0,r*1.32),(.075,r*1.32),(.095,r*1.08)], M['ACIER'], (x,y+s*.026,z), n=4, nom='ecrou', bev=.008), y); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = (Matrix.Rotation(-pi/2 if s < 0 else pi/2, 3, 'Z') @ Matrix.Rotation(pi/4+a, 3, 'X')).to_quaternion()
    _face(ondule(0, .15, r*.56, r*.08, 7, 'ACIER', (x,y+s*.03,z), seg=20), y)

def eclisse(x0, x1, n=4):
    for s in (-1, 1):
        p = [(s*.07,.31),(s*.15,.30),(s*.165,.26),(s*.115,.20),(s*.115,.06),(s*.19,-.02),(s*.19,-.07),(s*.09,-.035)]
        o = profil(p, x1-x0, M['NOIR'], 'eclisse', bev=.014); o.data.transform(Matrix.Rotation(R90, 4, 'Z')); o.data.transform(Matrix.Translation(((x0+x1)/2, 0, 0)))
        # la rotation envoie y vers -x puis x vers y : le profil garde (y, z)
        for k in range(n): boulon_rail(x0+.15+(x1-x0-.3)*k/(n-1), s*.115, .13, .074, random.uniform(-.25,.25))

def crosse_traverse():
    '''Bout de traverse en chene goudronne, cerclee de fer, plaquee sous le rail.'''
    profil([(.56,-.24),(1.92,-.24),(1.92,-.47),(1.62,-.52),(1.30,-.70),(.98,-1.02),(.56,-1.10)], .46, M['TRAVERSE'], 'traverse', bev=.045, seg=3)
    for x, zb in ((.86,-1.075), (1.42,-.625)):
        for s in (-1, 1): boite((x, s*.238, (BAS+zb)/2-.01), (.13,.022,BAS-zb+.04), M['ACIER'], .008, nom='cerclage'); vis(x, s*.25, BAS-.12, M['VIF'], M['VIDE'], .042)
        boite((x, 0, zb-.004), (.13,.50,.024), M['ACIER'], .008, (0, -.19 if x < 1 else -.51, 0), 'cerclage')
    for x, z, l, a in ((.72,-.55,.42,.06), (1.15,-.45,.55,-.03), (1.05,-.72,.30,.10), (1.70,-.36,.24,.0)): boite((x, -.229, z), (l,.012,.011), M['VIDE'], .003, (0,a,0), 'fente du bois')
    profil([(.60,.66),(.44,.66),(.36,.56),(.40,.10),(.34,-.45),(.30,-1.02),(.36,-1.17),(.60,-1.17)], .56, M['NOIR'], 'plaque de couche', bev=.04)
    for k in range(7): boite((.352-.0105*k*.6, 0, .36-k*.205), (.05,.50,.05), M['GOMME'], .012, nom='strie')
    for z in (.42, -.72): vis(.485, -.28, z, M['VIF'], M['VIDE'], .05)

def moteur():
    '''Moteur de traction suspendu : carter de fonte nervure, flasque ouvert sur le bobinage.'''
    cx, cz = MOT; R = .70
    forme = lambda k: lisse([(cx+a*k, cz+b*k) for a, b in [(-.62,.60),(-.76,.10),(-.66,-.42),(-.30,-.70),(.22,-.73),(.64,-.46),(.78,.06),(.66,.60),(0,.66)]], 8)
    profil(forme(1), .80, M['SARCELLE'], 'carter', bev=.07, seg=4)
    for y in (-.26,-.13,0,.13,.26): profil(forme(1.075), .045, M['SARCELLE'], 'nervure', y=y, bev=.012)
    # berceau et brides sur la semelle du rail
    profil([(cx-.74,BAS+.0),(cx+.74,BAS+.0),(cx+.66,BAS-.24),(cx-.66,BAS-.24)], .74, M['NOIR'], 'berceau', bev=.035)
    for x in (cx-.56, cx+.56):
        for s in (-1, 1): boite((x, s*.37, BAS+.05), (.24,.16,.24), M['NOIR'], .03, nom='bride'); boulon_rail(x, s*.45, BAS+.03, .066, .2)
    for s in (-1, 1):
        y = s*.40
        _face(tour([(0,.62),(.07,.62),(.11,.58),(.11,.49),(.0,.47)], M['NOIR'], (cx,y,cz-.02), n=64, nom='flasque', ferme=True), y); _face(tour([(0,.48),(.012,.48)], M['VIDE'], (cx,y,cz-.02), n=48), y)
        if s < 0:
            _face(tour([(.0,.40),(.02,.40)], M['LUEUR'], (cx,y,cz-.02), n=48), y)
            for k in range(30):          # tetes de bobines
                t = 2*pi*k/30; c, q = math.cos(t), math.sin(t); c2, q2 = math.cos(t+.16), math.sin(t+.16)
                cable([(cx+.23*c, y-.01, cz-.02+.23*q), (cx+.30*c, y-.075, cz-.02+.30*q), (cx+.42*c2, y-.075, cz-.02+.42*q2), (cx+.475*c2, y-.0, cz-.02+.475*q2)], .021, M['FIL'], nom='bobinage', res=8)
        for k in range(5):
            t = 2*pi*k/5+pi/2; o = profil([(.14,-.075),(.30,-.05),(.52,-.06),(.60,-.10),(.60,.10),(.52,.06),(.30,.05),(.14,.075)], .06, M['NOIR'], 'rayon', bev=.016)
            o.matrix_world = Matrix.Translation((cx, y+s*.115, cz-.02)) @ Matrix.Rotation(-t, 4, 'Y')
        _face(tour([(.0,.21),(.12,.21),(.15,.18),(.15,.155),(.20,.15),(.225,.12)], M['NOIR'], (cx,y+s*.02,cz-.02), n=48, nom='moyeu'), y)
        _face(tour([(.0,.125),(.05,.12),(.075,.09),(.08,.0)], M['LAITON'], (cx,y+s*.235,cz-.02), n=40, nom='palier'), y)
        for k in range(10): t = 2*pi*(k+.5)/10+pi/2; boulon(cx+.555*math.cos(t), y+s*.105, cz-.02+.555*math.sin(t), .032, 'VIF', .012)

def berceau(l=.74):
    '''Berceau de fonte et quatre brides : tout ce qui pend sous le rail s'y accroche.'''
    cx = MOT[0]
    profil([(cx-.74,BAS+.0),(cx+.74,BAS+.0),(cx+.66,BAS-.24),(cx-.66,BAS-.24)], l, M['NOIR'], 'berceau', bev=.035)
    for x in (cx-.56, cx+.56):
        for s in (-1, 1): boite((x, s*.37, BAS+.05), (.24,.16,.24), M['NOIR'], .03, nom='bride'); boulon_rail(x, s*.45, BAS+.03, .066, .2)

def moteur_B(s1=4.45, flasque=True):
    '''La dynamo : moteur de traction couche sous le rail, collecteur de cuivre a nu, balais et etincelles.'''
    berceau(.62); C = -.90; P = lambda x, r, t: (x, r*math.cos(t), C+r*math.sin(t))
    tour([(3.10,.10),(s1+.35 if flasque else s1,.10)], M['VIF'], (0,0,C), nom='arbre'); m = (3.72+s1)/2
    # culasse de l'inducteur : tole epaisse, ailettes, poles boulonnes
    tour([(3.72,.50),(3.75,.54),(s1-.03,.54),(s1,.50)], M['SARCELLE'], (0,0,C), n=72, nom='inducteur')
    for k in range(26):
        t = 2*pi*k/26; o = boite((0,0,0), (s1-3.83,.030,.085), M['SARCELLE'], .008, nom='ailette'); o.matrix_world = Matrix.Translation(P(m,.565,t)) @ Matrix.Rotation(t-pi/2, 4, 'X')
    boite((m,-.585,C), (min(.40,s1-3.90),.10,.26), M['SARCELLE'], .03, nom='pole')
    for x in ((m-.115,m+.115) if flasque else (m,)): boulon_rail(x, -.63, C, .055, .2)
    # flasque avant ajoure
    if flasque:
        tour([(4.44,.56),(4.47,.59),(4.56,.59),(4.60,.55),(4.62,.40),(4.44,.40)], M['NOIR'], (0,0,C), n=64, ferme=True, nom='flasque avant'); tour([(4.46,.41),(4.50,.41)], M['LUEUR'], (0,0,C)); tour([(4.50,.20),(4.66,.19),(4.72,.14)], M['NOIR'], (0,0,C))
        for k in range(7):
            t = 2*pi*k/7; o = boite((0,0,0), (.07,.10,.30), M['NOIR'], .02, nom='rayon'); o.matrix_world = Matrix.Translation(P(4.58,.30,t)) @ Matrix.Rotation(t-pi/2, 4, 'X')
    # collecteur : lames de cuivre, mica noir entre elles, tetes de bobines
    tour([(3.24,.345),(3.56,.345)], M['VIDE'], (0,0,C), n=64)
    for k in range(44):
        t = 2*pi*k/44; o = boite((0,0,0), (.30,.040,.03), M['CONTACT'], .004, nom='lame'); o.matrix_world = Matrix.Translation(P(3.40,.352,t)) @ Matrix.Rotation(t-pi/2, 4, 'X')
        cable([P(3.55,.36,t), P(3.62,.45,t+.05), P(3.70,.44,t+.12), P(3.76,.36,t+.16)], .024, M['FIL'], nom='tete de bobine', res=6)
    # flasque arriere : couronne et quatre montants, on voit tout
    tour([(3.10,.56),(3.13,.59),(3.20,.59),(3.23,.56),(3.23,.44),(3.10,.44)], M['NOIR'], (0,0,C), n=64, ferme=True, nom='flasque arriere'); tour([(3.08,.22),(3.12,.24),(3.20,.24)], M['NOIR'], (0,0,C)); tour([(3.02,.10),(3.05,.13),(3.10,.13)], M['LAITON'], (0,0,C))
    for k in range(4):
        t = 2*pi*k/4+pi/4; o = boite((0,0,0), (.07,.11,.28), M['NOIR'], .02, nom='rayon'); o.matrix_world = Matrix.Translation(P(3.165,.33,t)) @ Matrix.Rotation(t-pi/2, 4, 'X')
        boite(P(3.47,.55,t), (.56,.07,.07), M['NOIR'], .02, (t,0,0), 'montant')
    # porte-balais : corps de laiton, charbon, ressort et tresse de cuivre
    for t in (pi, pi-.62, pi+.62):
        for x in (3.33, 3.47):
            o = boite((0,0,0), (.09,.12,.17), M['LAITON'], .012, nom='porte-balai'); o.matrix_world = Matrix.Translation(P(x,.47,t)) @ Matrix.Rotation(t-pi/2, 4, 'X')
            o = boite((0,0,0), (.06,.075,.08), M['VIDE'], .004, nom='charbon'); o.matrix_world = Matrix.Translation(P(x,.375,t)) @ Matrix.Rotation(t-pi/2, 4, 'X')
            cable([P(x,.56,t), P(x-.04,.66,t+.05), P(x-.08,.64,t+.18), P(x-.06,.56,t+.24)], .016, M['FIL'], nom='tresse', res=8)
    for t, x in ((pi-.18,3.36),(pi+.36,3.45),(pi+.05,3.30)): arc(P(x,.37,t), P(x+.10,.40,t+.20), 5, .025, .005, 1)
    lueur(P(3.40,.62,pi), 3.5, .04)
    if flasque: lueur(P(4.75,.35,pi-.3), 2, .04)

def engrenage(x, y, z, r, n, e=.10, mat='VIF', trous=5):
    p = []
    for k in range(n):
        for d, q in ((-.30,.90),(-.17,1.09),(.17,1.09),(.30,.90)): t = 2*pi*(k+d)/n; p.append((r*q*math.cos(t), r*q*math.sin(t)))
    o = profil(p, e, M[mat], 'engrenage', bev=.006, seg=1); o.location = (x, y, z)
    for k in range(trous):
        t = 2*pi*k/trous+.3; c = _face(tour([(-.3,r*.19),(.3,r*.19)], None, (x+r*.56*math.cos(t), y, z+r*.56*math.sin(t)), n=28, nom='coupe'), -1); c.hide_render = True
        m = o.modifiers.new('trou', 'BOOLEAN'); m.object = c; m.solver = 'EXACT'; o.modifiers.move(len(o.modifiers)-1, 0)
    return o

def moteur_C():
    '''La magneto : cinq aimants en fer a cheval, induit de cuivre, pignons et manivelle.'''
    berceau(.62); cx, C = MOT[0], -1.04
    u = lambda R, r, h: [(cx-R,h)]+[(cx-R*math.cos(a), C-R*math.sin(a)) for a in [pi*k/20 for k in range(21)]]+[(cx+R,h),(cx+r,h)]+[(cx+r*math.cos(a), C-r*math.sin(a)) for a in [pi*k/20 for k in range(21)]]+[(cx-r,h)]
    for k in range(5): profil(u(.68-.012*(k%2),.42,-.60), .115, M['BRIQUE'], 'aimant', y=-.26+.13*k, bev=.022)
    for s in (-1, 1): boite((cx+s*.55,0,-.51), (.27,.66,.22), M['VIF'], .02, nom='piece polaire')
    boite((cx,0,-.44), (1.46,.70,.07), M['NOIR'], .02, nom='semelle')
    for s in (-1, 1): boite((cx+s*.55,-.345,-.98), (.30,.05,.12), M['NOIR'], .015, nom='sangle'); boulon_rail(cx+s*.55, -.37, -.98, .05, .2*s)
    # induit bobine
    tour([(-.34,.34),(.34,.34)], M['NOIR'], (cx,0,C), 'Y', n=48, nom='induit'); _face(tour([(0,.40),(.02,.40)], M['LUEUR'], (cx,.10,C)), -1)
    for k in range(9): tore(.325-.004*(k%2), .022, M['FIL'], (cx,-.32+.045*k,C), (0,0,pi/2))
    for k in range(20): t = 2*pi*k/20; cable([(cx+.10*math.cos(t),-.35,C+.10*math.sin(t)),(cx+.18*math.cos(t+.1),-.395,C+.18*math.sin(t+.1)),(cx+.33*math.cos(t+.2),-.35,C+.33*math.sin(t+.2))], .019, M['FIL'], nom='bobinage', res=6)
    # train de pignons : l'induit entraine par la manivelle
    engrenage(cx, -.47, C, .17, 12, .09, 'LAITON', 0); _face(tour([(0,.075),(.10,.07),(.12,.05)], M['VIF'], (cx,-.50,C), n=24), -1)
    gx, gz = cx, C+.475
    engrenage(gx, -.47, gz, .305, 22, .09, 'ACIER', 5)
    _face(tour([(-.42,.09),(0,.09),(.07,.12),(.10,.12),(.13,.08)], M['LAITON'], (gx,-.46,gz), n=32, nom='axe'), -1)
    profil([(cx-.40,-.34),(cx+.40,-.34),(cx+.40,-.66),(cx+.30,-.76),(cx-.30,-.76),(cx-.40,-.66)], .10, M['SARCELLE'], 'boitier', y=-.35, bev=.03)
    for s in (-1, 1): boulon(cx+s*.34, -.40, -.42, .028, 'VIF', .01)
    # manivelle
    a = -.55; q = Vector((gx,-.60,gz)); e = q+Vector((.52*math.cos(a),0,.52*math.sin(a)))
    o = profil([(-.10,-.07),(.05,-.075),(.52,-.05),(.58,0),(.52,.05),(.05,.075),(-.10,.07)], .05, M['NOIR'], 'bras de manivelle', bev=.015); o.matrix_world = Matrix.Translation(q) @ Matrix.Rotation(-a, 4, 'Y')
    _face(tour([(0,.05),(.03,.06)], M['VIF'], (q.x,-.625,q.z), n=6), -1)
    _face(tour(courbe([(.0,.03),(.03,.065),(.12,.085),(.26,.075),(.34,.08),(.38,.05),(.39,.0)]), M['BAKE'], e, n=32, nom='poignee'), -1)
    arc((cx-.26,-.38,C+.20), (cx-.44,-.34,-.70), 6, .035, .006, 1); arc((cx+.20,-.38,C-.27), (cx+.34,-.35,C-.34), 4, .02, .006, 1)
    lueur((cx-.36,-.42,C+.30), 4, .05); lueur((cx,-.60,C-.2), 2.5, .05)

def moteur_D():
    '''La sous-station : ampoule a vapeur de mercure, bras de verre, cage de fer.'''
    berceau(.62); cx, Z = 3.80, -1.02; Q = lambda r, t, z: (cx+r*math.cos(t), r*math.sin(t), Z+z)
    M['MERCURE'] = lum('vapeur de mercure', (.10,.12,1), 3.4)
    tour(courbe([(-.56,.13),(-.50,.20),(-.34,.36),(-.10,.47),(.14,.46),(.34,.34),(.44,.20),(.52,.15)]), M['VERRE'], (cx,0,Z), 'Z', 72, nom='ampoule')
    tour(courbe([(-.50,.12),(-.36,.24),(-.10,.36),(.12,.34),(.28,.22),(.36,.08)]), M['VAPEUR'], (cx,0,Z), 'Z', 48, nom='vapeur'); tour(courbe([(-.52,.05),(-.38,.075),(-.18,.05),(.02,.085),(.18,.05),(.30,.01)]), M['MERCURE'], (cx,0,Z), 'Z', 32, nom='coeur')
    tour([(-.56,.17),(-.50,.19),(-.46,.17)], M['VIF'], (cx,0,Z), 'Z', 48, nom='bain de mercure')
    for k in range(6):          # bras d'anode
        t = 2*pi*k/6+.52; cable([Q(.36,t,-.16),Q(.52,t,-.13),Q(.60,t,.02),Q(.60,t,.20)], .078, M['VERRE'], nom='bras de verre'); cable([Q(.24,t,-.14),Q(.50,t,-.12),Q(.595,t,.04),Q(.60,t,.14)], .026, M['MERCURE'], [.6,1,1,.8], nom='vapeur')
        tour([(.17,.085),(.19,.10),(.30,.10),(.34,.07),(.37,.03)], M['CONTACT'], Q(.60,t,0), 'Z', 28, nom='anode'); cable([Q(.60,t,.35),Q(.60,t,.46),Q(.50,t,.56),Q(.42,t,.60)], .024, M['TRESSE'], nom='fil')
    # cage et pied
    for k in range(6):
        t = 2*pi*k/6; cable([Q(.62,t,.56),Q(.74,t,.30),Q(.73,t,-.18),Q(.52,t,-.52),Q(.30,t,-.66)], .032, M['NOIR'], nom='arceau')
    tore(.745, .030, M['NOIR'], (cx,0,Z+.06), (0,pi/2,0))
    for k in range(6): t = 2*pi*k/6; sphere(.045, Q(.765,t,.06), M['VIF'])
    tour([(-.80,.10),(-.78,.24),(-.70,.33),(-.60,.35),(-.55,.31),(-.52,.20)], M['SARCELLE'], (cx,0,Z), 'Z', 64, nom='pied'); tour([(-.88,.05),(-.86,.09),(-.80,.09)], M['LAITON'], (cx,0,Z), 'Z', 6)
    tour([(.50,.64),(.52,.67),(.60,.67),(.62,.62)], M['NOIR'], (cx,0,Z), 'Z', 64, nom='couronne'); tour([(.36,.17),(.40,.22),(.52,.24)], M['CERAM'], (cx,0,Z), 'Z', 40)
    boite((cx,-.352,Z-.66), (.26,.02,.10), M['LAITON'], .006, nom='plaque')
    tuyau([(cx+.28,-.10,Z-.68),(cx+.55,-.16,Z-.66),(cx+.74,-.20,Z-.36),(4.62,-.20,-1.02)], .045, 'CUIVRE')
    arc(Q(.05,0,-.44), Q(.30,-pi/2+.45,.06), 8, .035, .006, 0); arc(Q(.05,2,-.44), Q(.28,-pi/2-.7,.12), 8, .035, .006, 0)
    lueur((cx,-.86,Z+.1), 5, .1); lueur((cx+.5,-.75,Z-.5), 2.5, .1)

def moteur_E():
    '''Choix retenu : la dynamo (B), avec l'ampoule a vapeur de mercure de la sous-station (D) couchee dans son nez.'''
    moteur_B(4.10, False); C = -.90; P = lambda x, r, t: (x, r*math.cos(t), C+r*math.sin(t))
    M['MERCURE'] = lum('vapeur de mercure', (.03,.22,1), 3.6); e = [n for n in M['VAPEUR'].node_tree.nodes if n.type == 'EMISSION'][0]; e.inputs[0].default_value = (.07,.24,1,1); e.inputs[1].default_value = 1.5
    tour([(4.07,.60),(4.09,.63),(4.17,.63),(4.19,.60),(4.19,.30),(4.07,.30)], M['NOIR'], (0,0,C), n=64, ferme=True, nom='flasque'); tour([(4.08,.32),(4.12,.32)], M['VIDE'], (0,0,C))
    tour([(4.10,.22),(4.22,.21),(4.25,.17)], M['CERAM'], (0,0,C), nom='culot')
    # ampoule, vapeur, coeur
    tour(courbe([(4.22,.15),(4.28,.24),(4.40,.37),(4.56,.42),(4.72,.36),(4.83,.20),(4.88,.09)]), M['VERRE'], (0,0,C), n=72, nom='ampoule')
    tour(courbe([(4.25,.10),(4.34,.22),(4.48,.32),(4.62,.32),(4.74,.22),(4.80,.08)]), M['VAPEUR'], (0,0,C), n=48, nom='vapeur')
    tour(courbe([(4.24,.05),(4.36,.085),(4.48,.055),(4.60,.10),(4.70,.05),(4.78,.01)]), M['MERCURE'], (0,0,C), n=32, nom='coeur')
    for k in range(6):          # bras d'anode, coiffes de cuivre branchees dans le flasque
        t = 2*pi*k/6; cable([P(4.52,.34,t),P(4.56,.46,t),P(4.48,.52,t),P(4.32,.52,t)], .060, M['VERRE'], nom='bras de verre'); cable([P(4.52,.26,t),P(4.555,.44,t),P(4.48,.515,t),P(4.34,.52,t)], .022, M['MERCURE'], [.6,1,1,.8], nom='vapeur')
        tour([(4.17,.055),(4.19,.078),(4.32,.078),(4.355,.06)], M['CONTACT'], P(0,.52,t), n=28, nom='anode')
    # cage : elle prolonge le fut de la dynamo
    for k in range(6): t = 2*pi*(k+.5)/6; cable([P(4.12,.60,t),P(4.40,.655,t),P(4.66,.62,t),P(4.86,.44,t),P(4.95,.24,t)], .036, M['NOIR'], nom='arceau'); sphere(.045, P(4.44,.675,t), M['VIF'])
    tore(.655, .030, M['NOIR'], (4.44,0,C)); tour([(4.88,.20),(4.90,.27),(4.98,.27),(5.02,.22),(5.05,.10)], M['NOIR'], (0,0,C), n=48, nom='nez'); tour([(5.03,.09),(5.08,.08),(5.10,.05)], M['LAITON'], (0,0,C), n=6)
    arc(P(4.26,.03,0), P(4.62,.27,pi+.35), 8, .035, .006, 0); arc(P(4.26,.03,2), P(4.60,.27,pi-.7), 8, .035, .006, 0)
    lueur(P(4.56,.95,pi), 5, .1); lueur(P(4.10,.78,pi+.5), 1.5, .06)
MOTEURS = dict(A=moteur, B=moteur_B, C=moteur_C, D=moteur_D, E=moteur_E)

def coffre():
    '''Bloc de culasse sous le rail : poignee, detente, et le couteau du disjoncteur au-dessus.'''
    profil([(1.90,BAS),(3.12,BAS),(3.10,-.40),(2.98,-.50),(1.98,-.50),(1.90,-.44)], .50, M['NOIR'], 'culasse', bev=.03)
    pontet(2.44, -.49)
    rivets((2.02,-.33),(2.98,-.33), 5, -.252, .028)
    # disjoncteur a couteau : deux machoires, une lame de cuivre rabattue vers l'arriere
    for x in (2.05, 2.62):
        boite((x,0,HAUT+.035), (.26,.36,.09), M['CERAM'], .025, nom='socle')
        for s in (-1, 1): boite((x,s*.075,HAUT+.16), (.15,.035,.20), M['CONTACT'], .01, nom='machoire')
    tour([(-.13,.045),(.13,.045)], M['VIF'], (2.62,0,HAUT+.17), 'Y', n=6, nom='pivot')
    a = 2.80; q = Vector((2.62,0,HAUT+.17))
    o = profil([(-.09,-.075),(.62,-.06),(.70,-.04),(.70,.04),(.62,.06),(-.09,.075)], .07, M['CONTACT'], 'couteau', bev=.012); o.matrix_world = Matrix.Translation(q) @ Matrix.Rotation(-a, 4, 'Y')
    o = tour(courbe([(.60,.055),(.66,.085),(.80,.075),(.98,.095),(1.08,.07),(1.10,.0)]), M['BAKE'], q, n=32, nom='manche'); o.rotation_euler = (0, -a, 0)

def patin():
    '''Le frotteur : semelle relevee aux deux bouts, plaquee sous le rail, manche isole pour la main avant.'''
    x0, x1 = (5.02 if CHX['moteur'] == 'E' else 4.80), 5.86; z = BAS-.01
    profil([(x0-.10,z-.13),(x0+.10,z),(x1-.12,z),(x1+.10,z-.13),(x1+.10,z-.20),(x1-.10,z-.16),(x0+.10,z-.16),(x0-.10,z-.20)], .60, M['ACIER'], 'semelle', bev=.018)
    boite(((x0+x1)/2,0,z-.21), (x1-x0-.28,.42,.10), M['NOIR'], .025, nom='porte-patin')
    for x in (x0+.24, x1-.24):
        isolateur(-.70, -.28, .185, 3, (x,0,BAS+.02), 'Z'); boite((x,0,-.75), (.22,.30,.12), M['NOIR'], .03, nom='chape'); boulon_rail(x, -.15, -.75, .052, .1)
    tour(courbe([(x0+.10,.10),(x0+.16,.145),(x0+.45,.15),(x1-.45,.15),(x1-.16,.145),(x1-.10,.10)]), M['GRIP'], (0,0,-.89), n=40, nom='manche avant')
    for x in (x0+.40,(x0+x1)/2,x1-.40): tore(.150, .014, M['VIDE'], (x,0,-.89))
    for x in (x0+.09, x1-.09): tour([(-.04,.12),(-.03,.165),(.03,.165),(.04,.12)], M['LAITON'], (x,0,-.89), nom='virole')

def frette():
    '''Frette de fonte boulonnee qui serre la bouche sur le bout du rail.'''
    for s in (-1, 1):
        profil([(5.80,.70),(6.10,.70),(6.16,.62),(6.16,-.26),(6.08,-.36),(5.82,-.36),(5.76,-.26),(5.76,.62)], .10, M['NOIR'], 'frette', y=s*.30, bev=.022)
        for z in (.52, -.18): boulon_rail(5.96, s*.35, z, .075, .15*s)
    for z in (.70, -.36): boite((5.96,0,z), (.30,.70,.08), M['NOIR'], .02, nom='frette')
def dard(x0, x1, z, n=3, r=.075):
    '''Electrode de cuivre isolee, au centre.'''
    xb = x0+.15*n; ondule(x0, xb, .13, .085, n, 'CERAM', (0,0,z)); tour([(xb-.04,.12),(xb,.135),(xb+.08,.135),(xb+.12,.10)], M['LAITON'], (0,0,z)); tour([(xb+.10,r),(x1-.32,r*.93),(x1,.004)], M['CONTACT'], (0,0,z), n=24, nom='dard')

def bouche_A():
    '''La cisaille : machoires de desincarceration, crans decoupes au chalumeau, gros axes.'''
    frette(); C = .17
    haut = [(5.86,.64),(6.28,.67),(6.58,.93),(7.02,1.03),(7.50,.93),(7.88,.62),(8.10,.14),(7.86,.44),(7.62,.60),(7.47,.40),(7.36,.66),(7.08,.71),(6.80,.63),(6.58,.45),(6.34,.30),(5.86,.27)]
    bas  = [(5.86,-.02),(6.30,-.04),(6.54,-.20),(6.78,-.36),(7.02,-.40),(7.14,-.14),(7.30,-.39),(7.52,-.24),(7.80,.10),(7.74,-.34),(7.38,-.70),(6.92,-.82),(6.50,-.73),(6.18,-.46),(5.86,-.31)]
    for p, l, e in ((haut, .20, .13), (bas, .24, .16)):
        profil(p, l, M['MACH'], 'machoire', bev=.030, seg=2)
        g = [(x+(.06 if x > 7.6 else 0)*-1, z) for x, z in p]          # flasques de renfort, en retrait des crans
        mz = max(z for _, z in p) if p is haut else min(z for _, z in p)
        for s in (-1, 1):
            f = [(5.9,.60),(6.28,.63),(6.60,.88),(7.02,.965),(7.42,.88),(7.62,.70),(7.20,.76),(6.80,.70),(6.52,.52),(6.28,.36),(5.9,.33)] if p is haut else [(5.9,-.08),(6.24,-.10),(6.48,-.30),(6.72,-.47),(7.00,-.53),(7.40,-.46),(7.34,-.62),(6.92,-.755),(6.54,-.67),(6.24,-.42),(5.9,-.27)]
            profil(f, .08, M['NOIR'], 'flasque', y=s*(l/2+.035), bev=.02)
    for x, z in ((6.70,.80),(7.10,.86)): boulon_rail(x, -.17, z, .058, .2)
    for x, z in ((6.66,-.56),(7.06,-.64)): boulon_rail(x, -.19, z, .058, -.1)
    dard(6.00, 7.02, C, 3)
    arc((7.00,0,C), (7.46,0,.43), 7, .05, .010); arc((7.00,0,C), (7.14,0,-.13), 6, .04, .010); arc((8.08,0,.17), (7.80,0,.09), 6, .035, .012, 2)
    lueur((7.2,-.10,.15), 30); lueur((7.75,-.05,.15), 16)

def bouche_B():
    '''La couronne : six bras cintres autour du dard, boules d'eclateur au bout.'''
    frette(); C = .17; n = 6
    tour([(6.10,.40),(6.14,.44),(6.30,.44),(6.36,.38),(6.40,.26)], M['NOIR'], (0,0,C), n=48, nom='moyeu')
    for k in range(12): t = 2*pi*k/12; tour([(6.30,.032),(6.385,.03)], M['ACIER'], (0,.40*math.cos(t),C+.40*math.sin(t)), n=6, nom='tete')
    dard(6.38, 7.62, C, 4, .06)
    for k in range(n):
        t = 2*pi*k/n+pi/6; c, s = math.cos(t), math.sin(t); P = lambda x, r: (x, r*c, C+r*s)
        cable([P(6.26,.34),P(6.50,.60),P(6.92,.76),P(7.36,.68),P(7.74,.42)], .066, M['MACH'], [1.15,1.15,1.0,.85,.55], nom='bras')
        for x, r, d in ((6.42,.52,(.75,1)),(6.51,.605,(.95,.85))):
            o = tour([(-.035,.07),(-.02,.135),(.02,.135),(.035,.07)], M['CERAM'], P(x,r), n=28, nom='perle'); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((d[0], d[1]*c, d[1]*s)).normalized().to_track_quat('X','Z')
        sphere(.085, P(7.76,.40), M['CONTACT'], nom='boule'); tour([(-.05,.075),(.05,.075)], M['LAITON'], P(7.28,.70), n=24)
    tore(.79, .028, M['CONTACT'], (6.94,0,C));
    for k in (0, 2, 3, 5):
        t = 2*pi*k/n+pi/6; arc((7.60,0,C), (7.72,.33*math.cos(t),C+.33*math.sin(t)), 6, .05, .009, 1)
    lueur((7.55,-.12,C), 34); lueur((6.95,-.1,C+.1), 14)

def bouche_C():
    '''Les cornes : parafoudre a cornes, l'arc nait en bas et grimpe en s'ecartant.'''
    frette(); C = .17
    boite((6.22,0,C), (.14,.50,.98), M['NOIR'], .035, nom='platine')
    for s in (1, -1):
        z = C+s*.29; ondule(6.28, 6.80, .125, .085, 4, 'CERAM', (0,0,z)); tour([(6.77,.13),(6.80,.155),(6.90,.155),(6.94,.12)], M['LAITON'], (0,0,z))
        q = courbe([(6.88,z),(7.02,C+s*.20),(7.16,C+s*.105),(7.34,C+s*.16),(7.58,C+s*.36),(7.82,C+s*.60),(7.98,C+s*.88)], 4)
        cable([(x,0,v) for x, v in q], .115, M['CORNE'], [1.0-.80*(k/(len(q)-1))**1.7 for k in range(len(q))], nom='corne', res=6)
        for k in range(5): p = q[2+k];
        for x, w in ((6.36,.44),): boulon_rail(x-.14, -.25, C+s*w, .05, .2)
    arc((7.16,0,C+.02), (7.17,0,C-.02), 3, .01, .02, 0)
    for x, h, w, r in ((7.36,.11,.009,1),(7.56,.27,.009,1),(7.80,.51,.010,2)): arc((x,0,C+h), (x+.02,0,C-h), 8, .02+.10*h, w, r)
    lueur((7.25,-.16,C), 18); lueur((7.75,-.05,C), 30)

def bouche_D():
    '''Le canon a bobines : le rail continue, ouvert en deux, serre dans trois bobines ; museau carre.'''
    C = .19
    for z, h, l in ((.52,.20,.40), (-.14,.20,.46)): boite((6.88,0,z), (2.0,l,h), M['RAIL'], .02, nom='demi-rail')
    for z in (.40, -.02): boite((6.88,0,z), (2.02,.24,.05), M['CONTACT'], .01, nom='semelle cuivre')
    tour([(6.0,.075),(7.80,.075)], M['LUEUR'], (0,0,C), nom='plasma')
    for x in (6.02, 6.62, 7.22):
        for d in (0, .40): tour([(x+d-.04,.60),(x+d-.025,.64),(x+d+.025,.64),(x+d+.04,.60),(x+d+.04,.40),(x+d-.04,.40)], M['NOIR'], (0,0,C), n=64, ferme=True, nom='joue')
        for k in range(5): tore(.51, .038, M['FIL'], (x+.05+.075*k,0,C)); tore(.565, .032, M['FIL'], (x+.0875+.075*k,0,C)) if k < 4 else None
        for t in (.5, 2.64, 3.64, 5.78): tour([(x-.07,.024),(x+.47,.024)], M['LAITON'], (0,.60*math.cos(t),C+.60*math.sin(t)), n=6, nom='tirant')
        boite((x+.20,-.50,C+.40), (.20,.14,.12), M['CERAM'], .02, (.75,0,0), 'borne')
    # museau : bloc de fonte carre, event decoupe, contacts apparents
    for z in (.68, -.30): profil([(7.70,z-.13),(8.02,z-.13),(8.10,z-.05),(8.10,z+.05),(8.02,z+.13),(7.70,z+.13)], .84, M['NOIR'], 'museau', bev=.03)
    for s in (-1, 1):
        profil([(7.70,.60),(8.04,.60),(7.96,.36),(8.04,.19),(7.96,.02),(8.04,-.22),(7.70,-.22)], .16, M['NOIR'], 'museau', y=s*.34, bev=.022)
        for z in (.68, -.30): boulon_rail(7.86, s*.42, z, .062, .2)
        for z in (.36, .02): boite((7.80, s*.425, z), (.16,.012,.09), M['VIDE'], .01, nom='event')
    for k in range(4): lame([(7.74+k*.09,.80),(7.80+k*.09,.80),(7.74+k*.09,.93)], .5, 0, 'NOIR') if k < 3 else None
    for z, s in ((.52,-1),(-.14,1)): pointe((7.88,0,z+s*.03), (1,0,s*.30), .40, .10, 'CONTACT', 4)
    arc((8.16,0,.40), (8.14,0,-.02), 7, .06, .014, 3); arc((7.80,0,C), (8.10,0,.38), 5, .04, .009, 1)
    for x in (6.52, 7.12, 7.70): lueur((x,-.20,C), 5, .05)
    lueur((8.12,-.08,C), 26)

def bouche_E():
    '''Choix retenu : canon a trois bobines (D) et couronne d'eclateur (B) devant.'''
    C = .19; n = 6
    for z, h, l in ((.52,.20,.40), (-.14,.20,.46)): boite((6.70,0,z), (1.60,l,h), M['RAIL'], .02, nom='demi-rail')
    for z in (.40, -.02): boite((6.70,0,z), (1.60,.24,.05), M['CONTACT'], .01, nom='semelle cuivre')
    tour([(5.9,.075),(7.50,.075)], M['LUEUR'], (0,0,C), nom='plasma')
    for x in (6.00, 6.47, 6.94):
        for d in (0, .33): tour([(x+d-.035,.62),(x+d-.02,.66),(x+d+.02,.66),(x+d+.035,.62),(x+d+.035,.40),(x+d-.035,.40)], M['NOIR'], (0,0,C), n=64, ferme=True, nom='joue')
        for k in range(4):
            tore(.52, .037, M['FIL'], (x+.055+.074*k,0,C))
            if k < 3: tore(.575, .032, M['FIL'], (x+.092+.074*k,0,C))
        boite((x+.165,-.50,C+.42), (.17,.14,.12), M['CERAM'], .02, (.75,0,0), 'borne'); sphere(.035, (x+.165,-.565,C+.485), M['LAITON'])
        lueur((x+.40,-.22,C), 4, .05)
    for k in range(6): t = 2*pi*k/6+.5; tour([(5.93,.024),(7.40,.024)], M['LAITON'], (0,.605*math.cos(t),C+.605*math.sin(t)), n=16, nom='tirant')
    # moyeu de fonte : il ferme les bobines et porte les bras
    tour([(7.36,.66),(7.39,.70),(7.55,.70),(7.60,.65),(7.64,.50),(7.72,.44),(7.76,.30)], M['NOIR'], (0,0,C), n=64, nom='moyeu')
    for k in range(12): t = 2*pi*(k+.5)/12; o = tour([(7.56,.062),(7.605,.062),(7.61,.045),(7.675,.045),(7.69,.03)], M['ACIER'], (0,.59*math.cos(t),C+.59*math.sin(t)), n=6, nom='tete de vis')
    dard(7.74, 8.98, C, 4, .065)
    for k in range(n):
        t = 2*pi*k/n+pi/6; c, s = math.cos(t), math.sin(t); P = lambda x, r: (x, r*c, C+r*s)
        cable([P(7.62,.42),P(7.86,.68),P(8.28,.86),P(8.72,.76),P(9.10,.44)], .078, M['BRAS'], [1.15,1.15,1.0,.85,.55], nom='bras')
        for x, r, d in ((7.76,.585,(.68,1)),(7.86,.68,(.85,.9)),(7.97,.755,(1,.62))):
            o = tour([(-.04,.08),(-.022,.155),(.022,.155),(.04,.08)], M['CERAM'], P(x,r), n=28, nom='perle'); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((d[0], d[1]*c, d[1]*s)).normalized().to_track_quat('X','Z')
        tour([(-.06,.10),(-.045,.115),(.045,.115),(.06,.10)], M['LAITON'], P(8.28,.86), n=28, nom='collier du bras')
        sphere(.098, P(9.12,.42), M['CONTACT'], nom='boule')
    tore(.86, .034, M['CONTACT'], (8.28,0,C))
    for k in (0, 1, 3, 4): t = 2*pi*k/n+pi/6; arc((8.96,0,C), (9.09,.34*math.cos(t),C+.34*math.sin(t)), 6, .05, .010, 1)
    lueur((8.95,-.12,C), 36); lueur((8.3,-.1,C+.05), 14)
BOUCHES = dict(A=bouche_A, B=bouche_B, C=bouche_C, D=bouche_D, E=bouche_E)
# Choix de l'utilisateur, partie par partie. Essai : PATIN_ESSAI='moteur:ABCD' rend une image par variante.
CHX = dict(bouche='E', moteur='E', energie='A', patin='E', crosse='C', camo='E')          # bouche E = D+B, moteur E = B+D, patin E = C+D
def bouche(): BOUCHES[CHX['bouche']]()

# ---- partie 3 : l'energie dans l'ame du rail. Chaque fonction pose le rail et ce qui brille dedans.
def capsule(x, z, l, h, n=12):
    r = h/2; return [(x+s*(l/2-r)+r*math.cos(a), z+r*math.sin(a)) for s, a0 in ((1,-pi/2),(-1,pi/2)) for a in [a0+pi*k/n for k in range(n+1)]]

def energie_A():
    '''Les fenetres : trois hublots cercles de cuivre, un arc vivant court dans le rail.'''
    T = [(4.20,AME,.48,.30), (4.80,AME,.48,.30), (5.40,AME,.48,.30)]; rail_unique(.58, 6.02, T)
    for x, z, l, h in T:
        for y in (-.070, .070): cable([(a,y,b) for a, b in capsule(x, z, l+.03, h+.03, 5)], .024, M['CONTACT'], nom='cercle', cyc=True, res=6)
        for a, b in ((x-l/2-.045,z),(x+l/2+.045,z)): sphere(.017, (a,-.078,b), M['LAITON'])
        for dx in (-.09, .09): tour([(-h/2,.010),(h/2,.010)], M['NOIR'], (x+dx,-.055,z), 'Z', n=10, nom='barreau')
    for x in (3.93, 4.50, 5.10, 5.68): tour([(-.07,.035),(.07,.035)], M['CONTACT'], (x,0,AME), n=16, nom='relais')
    for a, b in ((3.95,4.50),(4.50,5.10),(5.10,5.68)): arc((a+.05,0,AME), (b-.05,0,AME), 9, .075, .013, 0); arc((a+.05,0,AME), (b-.05,0,AME), 10, .10, .005, 0)
    for x, *_ in T: lueur((x,-.17,AME), 2.2, .05); lueur((x,.25,AME), 2, .05)

def energie_B():
    '''Les lampes : six triodes au garde-a-vous dans le creux du rail, filament orange et halo bleu.'''
    rail_unique(.58, 6.02, []); y = -.195; z0 = -.115
    boite((4.86,y,z0+.012), (1.86,.23,.035), M['BAKE'], .01, nom='platine')
    for k in range(6):
        x = 4.06+.32*k; z = z0+.03
        tour([(0,.105),(.045,.105),(.055,.092),(.075,.092)], M['CERAM'], (x,y,z), 'Z', 32, nom='support'); tour([(.07,.080),(.125,.080),(.135,.074)], M['LAITON'], (x,y,z), 'Z', 32, nom='culot')
        tour(courbe([(.125,.072),(.17,.088),(.27,.090),(.34,.074),(.375,.030),(.405,.006)], 6), M['VERRE'], (x,y,z), 'Z', 32, nom='ampoule')
        tour([(.215,.050),(.305,.050)], M['NOIR'], (x,y,z), 'Z', 6, nom='anode'); tour([(.300,.062),(.308,.062)], M['VIF'], (x,y,z), 'Z', 24, nom='mica')
        cable([(x-.040,y-.02,z+.15),(x-.030,y-.055,z+.205),(x,y-.04,z+.16),(x+.030,y-.055,z+.205),(x+.040,y-.02,z+.15)], .0075, M['FILAMENT'], nom='filament', res=8)
        tour(courbe([(.300,.050),(.325,.070),(.355,.045),(.372,.01)], 5), M['VAPEUR_B'], (x,y,z), 'Z', 24, nom='halo')
        for d in (-.045, .045): cable([(x+d,-.075,z0+.03),(x+d,-.066,.18),(x+d*.6,-.062,.31)], .010, M['TRESSE' if d < 0 else 'FIL'], nom='fil')
        lueur((x,y-.17,z+.17), .28, .03, (1,.35,.08)); lueur((x,y-.15,z+.36), .35, .03)
    for z in (z0+.17, z0+.33): tour([(3.86,.011),(5.86,.011)], M['VIF'], (0,-.335,z), n=12, nom='garde')
    for x in (3.88, 4.86, 5.84): cable([(x,-.30,-.13),(x,-.335,-.10),(x,-.335,.24),(x,-.30,.30),(x,-.19,.33)], .015, M['NOIR'], nom='arceau')

def energie_C():
    '''La fissure : la foudre a fendu l'ame du rail et grave ses branches dans l'acier.'''
    random.seed(7); n = 34; X = [3.90+1.84*k/n for k in range(n+1)]; m = AME; L = []          # ligne brisee et sa largeur
    for k in range(n+1): m += random.uniform(-.050,.050)+(AME-m)*.30; L.append((X[k], m, 0 if k in (0,n) else (.018+.046*math.sin(pi*k/n)**.7)*random.uniform(.55,1.35)))
    haut = [(x, z+w) for x, z, w in L]; bas = [(x+.012, z-w) for x, z, w in L[1:-1]][::-1]
    rail_unique(.58, 6.02, [], [haut+bas]); boite((4.82,0,AME), (1.84,.03,.36), M['PLASMA'], 0, nom='plasma')
    def veine(x, z, a, l, r, g=0):
        """Branche de Lichtenberg : elle garde son cap, casse net et se divise ; r = rayon a la naissance."""
        p = [(x,-.0605,z)]; L0 = l; cap = a
        while l > 0:
            a = cap+random.uniform(-.65,.65); d = random.uniform(.022,.045); x += d*math.cos(a); z += d*math.sin(a); l -= d
            if not -.035 < z < .300 or not 3.12 < x < 5.84: break
            p.append((x, -.0605, z))
            if g < 3 and random.random() < .42: veine(x, z, cap+random.choice((-1,1))*random.uniform(.45,.95), l*random.uniform(.4,.75), r*.62, g+1)
        if len(p) > 1:
            o = cable(p, r, M['VEINE'], [1-.7*k/(len(p)-1) for k in range(len(p))], nom='veine', res=1)
            for bp in o.data.splines[0].bezier_points: bp.handle_left_type = bp.handle_right_type = 'VECTOR'
    for x, z in haut[2:-1:4]: veine(x, z, random.uniform(.5,1.1) if random.random() < .5 else random.uniform(2.0,2.6), .30, .0058)
    for x, z in bas[2:-1:4]: veine(x, z, -random.uniform(.5,1.1) if random.random() < .5 else -random.uniform(2.0,2.6), .26, .0058)
    for a in (2.75, 3.10, 3.45): veine(L[0][0], L[0][1], a, .85, .0075)
    for x in (4.2, 4.8, 5.4): lueur((x,-.24,AME), 1.8, .05)

def energie_D():
    '''Le serpentin : un tube de Geissler en spirale devant un reflecteur de cuivre.'''
    rail_unique(.58, 6.02, []); y, z = -.205, .115; x0, x1 = 4.24, 5.44
    boite((4.84,-.070,.12), (1.92,.022,.36), M['REFLET'], .008, nom='reflecteur'); rivets((3.95,.27),(5.73,.27), 9, -.083, .014, 'LAITON'); rivets((3.95,-.03),(5.73,-.03), 9, -.083, .014, 'LAITON')
    n = 10; h = [(x0+(x1-x0)*k/(n*8), y+.105*math.cos(k*pi/4), z+.105*math.sin(k*pi/4)) for k in range(n*8+1)]
    cable(h, .036, M['VERRE'], nom='serpentin de verre', res=4); cable(h, .021, M['PLASMA'], nom='gaz', res=4)
    for s, xb in ((-1,x0), (1,x1)):          # ampoules de bout, electrode, support
        q = [(0,.03),(.05,.06),(.14,.098),(.23,.075),(.30,.03)]; o = tour(courbe([(s*a, r) for a, r in q]), M['VERRE'], (xb,y,z), n=40, nom='ampoule'); tour(courbe([(s*a*.92+s*.01, r*.72) for a, r in q]), M['VAPEUR_B'], (xb,y,z), n=32, nom='vapeur')
        tour([(s*.10,.018),(s*.28,.018)], M['VIF'], (xb,y,z), n=12, nom='electrode'); tour([(s*.27,.05),(s*.29,.066),(s*.40,.066),(s*.42,.04)], M['LAITON'], (xb,y,z), n=28, nom='culot')
        cable([(xb,y+.105,z),(xb+s*.03,y+.05,z+.01),(xb+s*.06,y,z)], .030, M['VERRE'], nom='raccord verre')
        boite((xb+s*.345,-.12,z), (.10,.12,.20), M['CERAM'], .02, nom='support')
    for x in (4.54, 4.84, 5.14): tore(.150, .011, M['NOIR'], (x,y,z)); boite((x,-.085,z), (.05,.03,.24), M['NOIR'], .008, nom='collier')
    for x in (4.45, 4.84, 5.23): lueur((x,-.42,z+.05), 1.0, .05)

ENERGIES = dict(A=energie_A, B=energie_B, C=energie_C, D=energie_D)

# ---- partie 4 : le patin et la poignee avant, pendus a un longeron boulonne sous le rail et sous les bobines
def bras_plat(a, b, y, l=.10, e=.045, mat='ACIER'):
    '''Barre plate entre deux points (x, z), axes compris.'''
    dx, dz = b[0]-a[0], b[1]-a[1]
    return boite(((a[0]+b[0])/2, y, (a[1]+b[1])/2), (math.hypot(dx,dz)+l, e, l), M[mat], .012, (0,-math.atan2(dz,dx),0), 'bras')

def longeron(x1=6.95):
    boite(((5.18+x1)/2,0,-.535), (x1-5.18,.24,.09), M['NOIR'], .018, nom='longeron')
    boite((5.34,0,-.37), (.26,.34,.28), M['NOIR'], .03, nom='sabot'); boulon_rail(5.34, -.17, -.37, .062, .2)
    for x in (5.68, 6.32, x1-.14): boulon(x, -.12, -.535, .034, 'VIF', .015)
    # le cable de l'ampoule remonte dans le longeron
    tuyau([(4.95,-.10,-1.13),(4.99,-.22,-1.33),(5.13,-.34,-1.36),(5.23,-.37,-1.08),(5.235,-.31,-.74),(5.24,-.14,-.55)], .056, 'GOMME')

def semelle(x0, x1, z, l=.46):
    '''Semelle de frotteur : bouts releves, face de cuivre usee dessous.'''
    profil([(x0,z+.15),(x0+.07,z+.05),(x0+.18,z),(x1-.18,z),(x1-.07,z+.05),(x1,z+.15),(x1-.05,z+.18),(x1-.13,z+.09),(x1-.21,z+.065),(x0+.21,z+.065),(x0+.13,z+.09),(x0+.05,z+.18)], l, M['ACIER'], 'semelle', bev=.012)
    boite(((x0+x1)/2,0,z-.018), (x1-x0-.42,l-.06,.045), M['CONTACT'], .008, nom='bande de contact')

def manche_bois(x0, x1, z, r=.145):
    m = (x0+x1)/2
    tour(courbe([(x0,r*.72),(x0+.07,r),(m-.28,r*.95),(m,r*1.08),(m+.28,r*.95),(x1-.07,r),(x1,r*.72)]), M['GRIP'], (0,0,z), n=48, nom='manche')
    for x in (x0, x1): tour([(-.05,r*.80),(-.035,r*1.12),(.035,r*1.12),(.05,r*.80)], M['LAITON'], (x,0,z), nom='virole')

def patin_A():
    '''Le frotteur : la vraie semelle du metro, sur deux ressorts, elle protege la main comme un patin de traineau.'''
    longeron(); z = -.84; zs = -1.33; xa, xb = 5.50, 6.76
    manche_bois(xa+.12, xb-.12, z)
    for x in (xa, xb):
        isolateur(-.72, -.575, .165, 2, (x,0,0), 'Z'); boite((x,0,z), (.15,.28,.25), M['NOIR'], .03, nom='chape'); boulon_rail(x, -.14, z, .050, .3)
        tour([(zs+.05,.036),(z-.10,.036)], M['VIF'], (x,0,0), 'Z', n=20, nom='tige'); ressort((x,0,zs+.07), (x,0,z-.13), .080, .018, 5)
        boite((x,0,zs+.09), (.22,.28,.05), M['NOIR'], .012, nom='assiette')
    semelle(5.36, 6.94, zs)
    for y in (-.15, .15): cable([(xb,y,z-.04),(xb-.16,y*1.5,z-.18),(xb-.24,y*1.4,zs+.22),(xb-.22,y,zs+.07)], .022, M['FIL'], nom='tresse de cuivre')
    for a, b in (((5.80,-.10,zs-.03),(5.95,-.16,zs-.20)), ((6.30,-.12,zs-.03),(6.52,-.18,zs-.17))): arc(a, b, 5, .035, .006, 1)
    lueur((6.1,-.25,zs-.20), 2.5, .05)

def patin_B():
    '''La manette : poignee verticale de conducteur de tramway, laiton et bois tourne, le patin fait garde-main.'''
    longeron(); zs = -.80; x = 6.02
    for a in (5.52, 6.70): isolateur(-.735, -.575, .165, 2, (a,0,0), 'Z')
    semelle(5.36, 6.94, zs)
    o = tour(courbe([(-.86,.115),(-.80,.17),(-.66,.165),(-.48,.135),(-.30,.150),(-.14,.135),(-.06,.115)]), M['GRIP'], (x,0,zs), 'Z', 48, nom='manette')
    tour([(-.09,.13),(-.075,.175),(-.02,.19),(.0,.19)], M['LAITON'], (x,0,zs), 'Z', 40, nom='virole')
    tour([(-.95,.04),(-.94,.10),(-.89,.145),(-.84,.145),(-.83,.12)], M['LAITON'], (x,0,zs), 'Z', 40, nom='pommeau')
    for k in (-.62, -.42, -.24): tore(.146, .010, M['VIDE'], (x,0,zs+k), (0,pi/2,0))
    # arceau de garde et sa vis
    cable([(6.62,0,zs+.02),(6.66,0,zs-.28),(6.60,0,zs-.66),(6.38,0,zs-.88),(x+.06,0,zs-.90)], .036, M['NOIR'], nom='garde'); sphere(.055, (6.62,0,zs-.02), M['LAITON'])
    arc((5.60,-.18,zs-.03), (5.78,-.20,zs-.16), 5, .035, .006, 1); arc((6.40,-.18,zs-.03), (6.56,-.20,zs-.13), 5, .03, .006, 1); lueur((6.3,-.32,zs-.18), 2.2, .05)

def patin_C():
    '''Le pantographe : ciseaux d'acier et gros ressort, la barre du bas est a la fois la poignee et l'archet.'''
    longeron(); h, b = -.64, -1.16; xa, xb = 5.52, 6.74
    for s in (-1, 1):
        y = s*.17; bras_plat((xa,h),(xb,b), y); bras_plat((xb,h),(xa,b), y+s*.05, mat='NOIR')
        boulon_rail((xa+xb)/2, y+s*.07, (h+b)/2, .052, .4)
        for x, z in ((xa,h),(xb,h),(xa,b),(xb,b)): boulon_rail(x, y+s*.07, z, .040, .2)
    for x in (xa, xb): boite((x,0,h), (.16,.26,.14), M['NOIR'], .02, nom='chape')
    ressort((xa+.10,0,h-.10), (xb-.10,0,h-.10), .068, .017, 13); tour([(xa,.026),(xb,.026)], M['VIF'], (0,0,h-.10), n=16, nom='tige')
    manche_bois(xa+.14, xb-.14, b, .14)
    for x in (xa, xb): boite((x,0,b), (.14,.30,.17), M['NOIR'], .025, nom='chape')
    # archet : bande de cuivre et ses deux cornes
    for y in (-.13, .13): cable([(5.22,y,b+.17),(5.30,y,b-.04),(5.46,y,b-.17),(5.70,y,b-.20),(6.56,y,b-.20),(6.80,y,b-.17),(6.98,y,b-.04),(7.08,y,b+.17)], .034, M['CONTACT'], nom='archet')
    for x in (xa, xb): boite((x,0,b-.13), (.07,.32,.12), M['NOIR'], .012, nom='etrier')
    arc((6.98,-.13,b-.04), (7.20,-.15,b+.06), 5, .04, .007, 1); arc((5.95,-.13,b-.22), (6.12,-.16,b-.34), 5, .03, .006, 1); lueur((6.9,-.30,b-.10), 2.5, .05)

def patin_D():
    '''La pompe : fut de bois cannele qui coulisse, son patin frotte une barre de cuivre et crache a chaque coup.'''
    longeron(); z = -.90; xa, xb = 5.42, 6.92
    boite(((xa+xb)/2,0,-.602), (xb-xa-.20,.20,.045), M['CONTACT'], .006, nom='barre de cuivre')
    for x in (xa, xb): boite((x,0,-.76), (.10,.28,.42), M['NOIR'], .03, nom='palier'); boulon_rail(x, -.14, -.70, .040, .3)
    tour([(xa-.06,.058),(xb+.07,.058)], M['VIF'], (0,0,z), n=28, nom='tringle'); tour([(0,.09),(.04,.09),(.06,.07)], M['LAITON'], (xb+.05,0,z), n=6)
    x0, x1 = 5.54, 6.44; n = 9; q = [(x0,.13),(x0+.05,.185)]
    for k in range(n): a = x0+.07+(x1-x0-.14)*k/n; d = (x1-x0-.14)/n; q += [(a,.205),(a+d*.62,.205),(a+d*.72,.175),(a+d*.92,.175)]
    tour(q+[(x1-.05,.185),(x1,.13)], M['GRIP'], (0,0,z), n=56, nom='pompe', bev=.006)
    for x in (x0, x1): tour([(-.035,.12),(-.03,.20),(.03,.20),(.035,.12)], M['LAITON'], (x,0,z), nom='virole')
    ressort((x1+.05,0,z), (xb-.06,0,z), .098, .021, 6)
    # le patin mobile, plaque contre la barre
    boite(((x0+x1)/2,0,-.685), (.62,.24,.07), M['ACIER'], .02, nom='patin mobile')
    for x in (x0+.16, x1-.16): boite((x,0,-.72), (.10,.18,.12), M['NOIR'], .015, nom='support')
    cable([(x1-.05,-.13,-.68),(x1+.12,-.24,-.72),(x1+.26,-.22,-.66),(x1+.34,-.12,-.56)], .024, M['FIL'], nom='tresse')
    for a, b in (((x0+.10,-.13,-.64),(x0-.08,-.19,-.70)), ((x1-.10,-.13,-.64),(x1+.10,-.20,-.62))): arc(a, b, 5, .03, .007, 1)
    lueur((x0+.02,-.32,-.64), 2.0, .04); lueur((x1+.04,-.32,-.62), 2.0, .04)

def patin_E():
    '''Choix retenu : la pompe (D) porte les ciseaux du pantographe (C), qui plaquent l'archet contre la barre de cuivre.'''
    longeron(7.10); z = -1.22; xa, xb = 5.44, 7.00; x0, x1 = 5.56, 6.48
    boite(((xa+xb)/2,0,-.602), (xb-xa+.16,.46,.045), M['CONTACT'], .006, nom='barre de cuivre')
    for x in (xa, xb):
        profil([(x-.05,-.62),(x+.05,-.62),(x+.05,z+.13),(x+.085,z+.08),(x+.085,z-.08),(x+.04,z-.13),(x-.04,z-.13),(x-.085,z-.08),(x-.085,z+.08),(x-.05,z+.13)], .24, M['NOIR'], 'palier', bev=.02); boulon_rail(x, -.12, z, .046, .3)
    tour([(xa-.06,.056),(xb+.10,.056)], M['VIF'], (0,0,z), n=28, nom='tringle'); tour([(0,.09),(.04,.09),(.06,.07)], M['LAITON'], (xb+.09,0,z), n=6)
    # fut cannele et son ressort de rappel
    n = 9; q = [(x0,.13),(x0+.05,.180)]; d = (x1-x0-.14)/n
    for k in range(n): a = x0+.07+d*k; q += [(a,.200),(a+d*.62,.200),(a+d*.72,.170),(a+d*.92,.170)]
    tour(q+[(x1-.05,.180),(x1,.13)], M['GRIP'], (0,0,z), n=56, nom='pompe', bev=.006)
    for x in (x0, x1): tour([(-.035,.12),(-.03,.197),(.03,.197),(.035,.12)], M['LAITON'], (x,0,z), nom='virole')
    ressort((x1+.05,0,z), (xb-.09,0,z), .098, .021, 6)
    # chariot, ciseaux, ressort de poussee
    c, h = z+.215, -.735; pa, pb = x0+.06, x1-.06
    boite(((x0+x1)/2,0,c), (x1-x0+.04,.30,.06), M['ACIER'], .015, nom='chariot')
    for s in (-1, 1):
        y = s*.165; bras_plat((pa,h),(pb,c+.03), y, .078, .036); bras_plat((pb,h),(pa,c+.03), y+s*.040, .078, .036, 'NOIR')
        boulon_rail((pa+pb)/2, y+s*.055, (h+c+.03)/2, .040, .4)
        for x, w in ((pa,h),(pb,h),(pa,c+.03),(pb,c+.03)): boulon(x, y+s*.055, w, .030, 'VIF', .012)
    ressort((pa+.06,0,(h+c)/2+.01), (pb-.06,0,(h+c)/2+.01), .062, .016, 11); tour([(pa,.022),(pb,.022)], M['VIF'], (0,0,(h+c)/2+.01), n=16, nom='tige')
    # archet : deux tubes de cuivre, cornes rabattues vers le bas
    for y in (-.185, .185): cable([(5.34,y*1.12,-.93),(5.36,y*1.06,-.80),(5.45,y,-.69),(5.62,y,-.660),(6.44,y,-.660),(6.62,y,-.69),(6.72,y*1.06,-.80),(6.74,y*1.12,-.93)], .033, M['CONTACT'], nom='archet')
    for x in (5.34, 6.74):
        for y in (-.207, .207): sphere(.046, (x,y,-.94), M['LAITON'])
    for x in (pa, pb): boite((x,0,-.700), (.07,.40,.07), M['NOIR'], .012, nom='traverse')
    for a, b in (((5.50,-.21,-.635),(5.36,-.27,-.70)), ((6.10,-.21,-.635),(6.26,-.26,-.74)), ((6.58,-.21,-.635),(6.80,-.26,-.68))): arc(a, b, 5, .03, .007, 1)
    for x in (5.55, 6.10, 6.70): lueur((x,-.36,-.68), 1.6, .04)
PATINS = dict(A=patin_A, B=patin_B, C=patin_C, D=patin_D, E=patin_E)

# ---- partie 5 : crosse et poignee arriere
def poignee_forme(mat, larg=.40):
    '''La forme de poignee, dans la matiere voulue, avec son talon.'''
    o = profil(lisse([(a-.28,b+.01) for a, b in [(2.26,-.48),(2.74,-.48),(2.70,-.74),(2.58,-1.02),(2.50,-1.38),(2.36,-1.50),(2.08,-1.44),(2.04,-1.30),(2.20,-1.0),(2.27,-.74)]], 6), larg, M[mat], 'poignee', bev=.12, seg=6)
    boite((1.955,0,-1.46), (.42,.36,.05), M['VIF'], .02, (0,.2,0), 'talon'); return o
def anneau_poignee(t, r, mat, dx=.0, res=6):
    '''Tour de lien autour de la poignee, t de 0 (haut) a 1 (bas).'''
    L = [(-.55,1.99,2.45),(-.73,1.98,2.42),(-1.0,1.91,2.31),(-1.29,1.76,2.23),(-1.42,1.79,2.17)]; z = -.60-.76*t
    for (z0,a0,b0), (z1,a1,b1) in zip(L, L[1:]):
        if z0 >= z >= z1: k = (z0-z)/(z0-z1); a, b = a0+(a1-a0)*k, b0+(b1-b0)*k; break
    p = .035; return cable([(a-r*.3,0,z+p),(a+.05,-.17,z+p*.7),((a+b)/2,-.205,z),(b-.05,-.17,z-p*.7),(b+r*.3,0,z-p),(b-.05,.17,z-p*.7),((a+b)/2,.205,z),(a+.05,.17,z+p*.7)], r, M[mat], nom='lien', cyc=True, res=res)
def couche(zb=-1.24, l=.54):
    '''Plaque de couche en fonte et semelle de caoutchouc strie.'''
    profil([(.60,.66),(.44,.66),(.37,.56),(.40,.10),(.35,zb*.45),(.31,zb+.14),(.37,zb),(.60,zb)], l, M['NOIR'], 'plaque de couche', bev=.04)
    n = int((.50-zb)/.12)
    for k in range(n): z = .46-k*.12; boite((.365-.045*k/n, 0, z), (.075,l-.05,.060), M['GOMME'], .014, nom='strie')
    for z in (.42, zb+.22): vis(.485, -l/2, z, M['VIF'], M['VIDE'], .05)

def crosse_A():
    '''La banquette : lattes vernies d'une rame de 2e classe, cintrees et vissees sur des joues de fonte.'''
    M['VERNI'] = bois('lattes vernies', (.36,.17,.050))
    bas = [(.58,-1.22),(.80,-1.21),(1.02,-1.14),(1.20,-.98),(1.36,-.80),(1.54,-.65),(1.74,-.56),(1.92,-.52)]; n = 7; H = -.255
    for k in range(n):
        t0, t1 = (k+.07)/n, (k+.93)/n
        profil([(x,H+(z-H)*t0) for x, z in bas]+[(x,H+(z-H)*t1) for x, z in bas[::-1]], .46, M['VERNI'], 'latte', bev=.016, seg=2)
        for x, z in (bas[1], bas[5]): vis(x-(.04 if x < 1 else 0), -.232, H+(z-H)*(k+.5)/n, M['LAITON'], M['VIDE'], .020 if x > 1 else .030)
    profil([(x,H+(z-H)*.97) for x, z in bas]+[(1.92,H),(.58,H)], .36, M['VIDE'], 'fond', bev=0)
    boite((1.86,0,-.38), (.10,.52,.30), M['NOIR'], .02, nom='ferrure')
    # plaque emaillee de classe
    boite((1.02,-.245,-.60), (.36,.030,.30), M['NOIR'], .012, nom='cadre'); boite((1.02,-.262,-.60), (.31,.016,.25), M['CREME'], .01, nom='email'); texte('2', (1.02,-.274,-.60), .23, M['SARCELLE'], .004)
    for sx in (-1, 1):
        for sz in (-1, 1): sphere(.012, (1.02+sx*.135,-.272,-.60+sz*.105), M['LAITON'])
    couche(); poignee_forme('VERNI')
    for z in (-.66, -1.16): vis(2.19 if z > -1 else 2.0, -.20, z, M['LAITON'], M['VIDE'], .045)

def crosse_B():
    '''Le tampon : butoir de wagon, gros ressort et plateau bombe qui encaisse le recul.'''
    C = -.54
    tour([(.36,.10),(.365,.40),(.385,.60),(.42,.635),(.47,.635),(.50,.60),(.52,.30),(.56,.20)], M['NOIR'], (0,0,C), n=72, nom='plateau'); tour([(.335,.02),(.345,.38),(.385,.535),(.40,.545)], M['CUIR'], (0,0,C), n=64, nom='coussin')
    tour([(.418,.640),(.470,.640)], M['CREME'], (0,0,C), n=72, nom='liston peint')
    tour([(.50,.115),(1.30,.115)], M['VIF'], (0,0,C), n=40, nom='tige'); ressort((.545,0,C), (1.05,0,C), .205, .042, 4)
    tour([(1.03,.20),(1.04,.285),(1.10,.300),(1.13,.265),(1.44,.255),(1.50,.275),(1.55,.275),(1.60,.20),(1.92,.150)], M['SARCELLE'], (0,0,C), n=64, nom='boisseau')
    for k in range(8): t = 2*pi*k/8; tour([(1.035,.030),(1.015,.030),(1.00,.022)], M['ACIER'], (0,.245*math.cos(t),C+.245*math.sin(t)), n=6, nom='ecrou')
    for x in (1.21, 1.38): tore(.268, .020, M['NOIR'], (x,0,C))
    for x in (1.295, 1.76):          # brides sous la semelle du rail
        boite((x,0,-.27), (.17,.74,.08), M['NOIR'], .02, nom='bride')
        for s in (-1, 1): boulon_rail(x, s*.36, -.27, .045, .2)
    boite((.57,0,.17), (.07,.50,.92), M['NOIR'], .025, nom='about'); [vis(.57, -.25, z, M['VIF'], M['VIDE'], .028) for z in (.50, -.14)]
    poignee_forme('NOIR', .36)
    for k in range(13): anneau_poignee(k/12, .040, 'CUIR')

def crosse_C():
    '''Les lames : ressort de suspension de wagon, lames empilees et bridees.'''
    A, B, S = Vector((1.80,-.40)), Vector((.60,-1.10)), Vector((1.08,-.50))
    def courbe_lame(t): return A*(1-t)**2+S*2*t*(1-t)+B*t*t
    def normale(t): d = (S-A)*2*(1-t)+(B-S)*2*t; d.normalize(); return Vector((-d.y, d.x))
    n = 7; e = .058; M['RESSORT'] = fonte('lames claires', (.50,.50,.48), nu=(.85,.84,.80), rouille=.35, usure=1.2, force=.3); M['RESSORT2'] = fonte('lames grises', (.20,.20,.20), nu=(.65,.65,.62), rouille=.5, usure=1.2, force=.3)
    for k in range(n):
        m = .085*k; ts = [m+(1-2*m)*i/24 for i in range(25)]
        h = [courbe_lame(t)+normale(t)*(e*k+.026) for t in ts]; b = [courbe_lame(t)+normale(t)*(e*k-.026) for t in ts]
        profil([tuple(p) for p in h]+[tuple(p) for p in b[::-1]], .40-.008*k, M['RESSORT' if k%2 == 0 else 'RESSORT2'], 'lame', bev=.010, seg=2)
    c = courbe_lame(.5); q = normale(.5); a = -math.atan2(-q.x, q.y); m = c+q*(e*(n-1)/2)          # bride centrale et ses etriers
    for d in (-.085, .085):
        w = m+Vector((q.y,-q.x))*d; boite((w.x,0,w.y), (.075,.47,e*n+.08), M['NOIR'], .016, (0,a,0), 'etrier')
        for f in (-1, 1): v = w+q*f*(e*n/2-.05); boulon(v.x, -.235, v.y, .032, 'VIF', .02)
    for p in (A, B): tour([(-.23,.075),(.23,.075)], M['NOIR'], (p.x,0,p.y), 'Y', n=40, nom='oeil'); boulon_rail(p.x, -.23, p.y, .050, .3)
    for s in (-1, 1): boite((A.x,s*.245,-.30), (.15,.045,.30), M['NOIR'], .02, nom='jumelle')
    # ressort qui tient l'ecart avec le rail, et tole de joue sous l'about
    ressort((.90,0,-.24), (.84,0,-.86), .110, .026, 6); boite((.90,0,-.26), (.32,.36,.05), M['NOIR'], .015, nom='assiette')
    couche(-1.24); poignee_forme('GOMME', .36)
    for k in range(13): anneau_poignee(k/12, .040, 'TRESSE')

def crosse_D():
    '''Les accus : trois piles en bocal de verre, plaques de cuivre et bornes de laiton, dans un panier de fer.'''
    pas = ((.79,-1.16,.165), (1.15,-.98,.165), (1.50,-.74,.150))
    for i, (x, zb, r) in enumerate(pas):
        zh = -.42; tour(courbe([(zb,r*.86),(zb+.03,r),(zh-.09,r),(zh-.04,r*.90),(zh,r*.74)], 5), M['VERRE'], (x,0,0), 'Z', 48, nom='bocal')
        tour([(zb+.02,r*.86),(zh-.12,r*.86)], M['VAPEUR_B'], (x,0,0), 'Z', 40, nom='electrolyte')
        for y in (-.055, .055): boite((x,y,(zb+zh)/2-.03), (r*1.15,.016,zh-zb-.14), M['CONTACT' if y < 0 else 'NOIR'], .004, nom='plaque')
        tour([(zh-.03,r*.80),(zh-.02,r*.92),(zh+.03,r*.92),(zh+.05,r*.75)], M['BAKE'], (x,0,0), 'Z', 40, nom='bouchon')
        for d in (-.055, .055): tour([(zh+.04,.030),(zh+.075,.030),(zh+.080,.018),(zh+.11,.018)], M['LAITON'], (x+d,-.05,0), 'Z', 6, nom='borne')
        lueur((x,-.30,(zb+zh)/2), 1.1, .05)
        boite((x,0,zb-.030), (.36,.42,.050), M['NOIR'], .012, nom='sole')
        tore(r+.012, .014, M['LAITON'], (x,0,zb+.13), (0,pi/2,0)); tore(r+.012, .014, M['LAITON'], (x,0,zh-.13), (0,pi/2,0))
    for (xa, *_), (xb, *_) in zip(pas, pas[1:]): cable([(xa+.055,-.05,-.325),(xa+.12,-.09,-.29),(xb-.12,-.09,-.29),(xb-.055,-.05,-.325)], .020, M['FIL'], nom='pont')
    cable([(1.555,-.05,-.325),(1.68,-.16,-.31),(1.80,-.26,-.30),(1.96,-.262,-.34)], .026, M['TRESSE'], nom='fil')
    # panier : longeron en escalier et montants
    for s in (-1, 1):
        bras_plat((.62,-1.19),(1.00,-1.19), s*.215, .055, .035, 'NOIR'); bras_plat((.98,-1.02),(1.36,-1.02), s*.215, .055, .035, 'NOIR'); bras_plat((1.34,-.78),(1.86,-.78+.28), s*.215, .055, .035, 'NOIR')
        for x, z in ((.985,-1.19),(1.340,-1.02),(1.70,-.60)): boite((x,s*.225,(z-.24)/2), (.050,.030,-.24-z+.06), M['NOIR'], .008, nom='montant'); boulon(x, s*.24, z+.03, .022, 'VIF', .008); boulon(x, s*.24, -.29, .022, 'VIF', .008)
    boite((1.15,-.172,-.72), (.17,.010,.20), M['PAPIER'], .003, nom='etiquette'); texte('N°2', (1.15,-.180,-.72), .09, M['BRIQUE'], .002)
    couche(-1.26); poignee_forme('BAKE')
    for z in (-.66, -1.16): vis(2.19 if z > -1 else 2.0, -.20, z, M['LAITON'], M['VIDE'], .045)

def crosse_0(): crosse_traverse(); poignee(1.98, -.49)
CROSSES = {'0': crosse_0, 'A': crosse_A, 'B': crosse_B, 'C': crosse_C, 'D': crosse_D}

# ---- partie 6 : matiere et camouflage special du rail (appele avant la pose du rail)
FLANC = [(.545,.205),(.43,.205),(.385,.17),(.345,.09),(.29,.062),(.13,.058),(.01,.066),(-.06,.10),(-.105,.20),(-.145,.34)]
def flanc(z):
    '''Demi-epaisseur du rail a la hauteur z : ce qu'on y pose epouse le vrai profil.'''
    if z >= FLANC[0][0]: return FLANC[0][1]
    for (a, ya), (b, yb) in zip(FLANC, FLANC[1:]):
        if a >= z >= b: return ya+(yb-ya)*(a-z)/(a-b)
    return FLANC[-1][1]
def dans_hublot(x, z, m=.05): return any(((x-h)/(.24+m))**2+((z-AME)/(.15+m))**2 < 1 for h in (4.20, 4.80, 5.40))

def camo_A():
    '''La foudre gravee : figures de Lichtenberg brulees dans l'acier, encore chargees.'''
    M['RAIL'] = fonte('rail foudroye', (.055,.056,.062), nu=(.42,.42,.42), rouille=.45, usure=1.0, coul=.3, force=.5)
    def veine(x, z, a, l, r, s, g=0):
        p = [(x,z)]; cap = a
        while l > 0:
            a = cap+random.uniform(-.7,.7); d = random.uniform(.022,.050); x += d*math.cos(a); z += d*math.sin(a); l -= d
            if z > .53 or z < -.135: cap = -cap; z = min(.53, max(-.135, z))
            if not .64 < x < 5.80 or dans_hublot(x, z): break
            p.append((x,z))
            if g < 3 and random.random() < (.24,.26,.22)[g]: veine(x, z, cap+random.choice((-1,1))*random.uniform(.45,1.0), min(.55,l)*random.uniform(.35,.75), r*.62, s, g+1)
        if len(p) < 2: return
        ray = [1-.7*k/(len(p)-1) for k in range(len(p))]
        for rr, e, m in ((r*2.6, .0015-r*2.6, 'VIDE'), (r, .004, 'VEINE')):
            if m == 'VIDE' and g > 1: continue
            o = cable([(x, s*(flanc(z)+e), z) for x, z in p], rr, M[m], ray, nom='veine', res=1)
            for bp in o.data.splines[0].bezier_points: bp.handle_left_type = bp.handle_right_type = 'VECTOR'
    for s in (-1, 1):
        for x, z, a, l in ((3.88,.17,2.7,1.0),(3.88,.08,3.5,.9),(2.05,.17,3.0,1.35),(2.05,.02,3.25,1.2),(5.75,.47,3.1,1.6),(3.55,.47,3.12,2.4),(4.5,-.04,-.5,.6),(5.1,-.04,-2.6,.6)): veine(x, z, a, l, .0095, s)
    for x in (1.0, 1.6, 3.4): lueur((x,-.34,.15), 1.0, .06)

def camo_B():
    '''La livree : peinture turquoise ecaillee de la rame, filet creme, bandes de danger et pochoir haute tension.'''
    M['RAIL'] = peinture('livree sarcelle', (.018,.12,.14), (.40,.35,.25), usure=1.15, rouille=.9, coul=.6)
    for s in (-1, 1):
        boite((3.20,s*.2045,.487), (5.20,.006,.042), M['CREME'], .002, nom='filet'); boite((3.20,s*.3500,-.203), (5.20,.006,.060), M['DANGER'], .002, nom='bande danger')
    profil([(.70,.02),(.96,.02),(.83,.25)], .012, simple('jaune de securite', (.62,.36,.02), .5), 'triangle', y=-.066, bev=.004)
    profil([(.845,.205),(.795,.115),(.828,.115),(.812,.045),(.868,.135),(.835,.135)], .006, M['VIDE'], 'eclair', y=-.075, bev=0)
    texte('DANGER DE MORT', (1.49,-.0665,.170), .150, M['CREME'], .003); texte('COURANT 750 VOLTS', (1.49,-.0675,.050), .080, M['CREME'], .003)

def camo_C():
    '''Le laiton grave : rinceaux d'entree de metro incrustes dans l'acier bleui, cabochon bleu au centre.'''
    M['RAIL'] = bleui('rail bleui', -.6, 7.2, (.050,.052,.060), rouille=.25, usure=.9); L = M['INCRUST'] = patine('laiton incruste', (.58,.34,.10), .18, nu=(.92,.72,.38))
    def trait(p, r, s, ray=None): cable([(x, s*(flanc(z)+.001), z) for x, z in p], r, L, ray, nom='rinceau', res=8)
    def volute(x, z, R, sx, sz, s, r=.0115, tours=1.35, a0=0):
        q = [(x+sx*R*(1-.86*t)*math.cos(a0+t*tours*2*pi), z+sz*R*(1-.86*t)*math.sin(a0+t*tours*2*pi)) for t in [k/14 for k in range(15)]]; trait(q, r, s, [1-.45*k/14 for k in range(15)]); sphere(r*1.7, (q[-1][0], s*(flanc(q[-1][1])+.002), q[-1][1]), L)
    for s in (-1, 1):
        for sx in (-1, 1):          # panneau arriere, symetrique
            c = 1.32; trait([(c+sx*.10,.13),(c+sx*.20,.21),(c+sx*.34,.245),(c+sx*.48,.19),(c+sx*.56,.09),(c+sx*.64,.02)], .0125, s, [.6,1,1.1,1,.8,.35]); volute(c+sx*.28, .115, .085, sx, 1, s, a0=pi/2); volute(c+sx*.47, .065, .060, sx, -1, s, a0=-pi/2, r=.010)
            trait([(c+sx*.10,.13),(c+sx*.18,.045),(c+sx*.30,.010),(c+sx*.40,.018)], .010, s, [.6,1,.8,.3]); trait([(c+sx*.36,.245),(c+sx*.46,.268),(c+sx*.58,.235)], .009, s, [.8,1,.3])
        o = tour([(0,.088),(.014,.088),(.020,.074),(.020,.062)], L, (1.32,s*.057,.13), n=40, nom='sertissure'); _face(o, s); _face(tour([(.0,.066),(.022,.058),(.036,.036),(.042,.0)], M['LUEUR'], (1.32,s*.057,.13), n=36, nom='cabochon'), s)
        n = 24; X = [.70+5.0*k/n for k in range(n+1)]          # liane sur le champignon
        trait([(x, .487+.022*(1 if k%2 else -1)) for k, x in enumerate(X)], .0085, s)
        for k, x in enumerate(X[1:-1], 1): d = 1 if k%2 else -1; trait([(x,.487+.020*d),(x+.05,.487-.002*d),(x+.095,.487+.028*d)], .009, s, [.5,1.25,.2])
        for z in (.535, .438): trait([(.62,z),(3.2,z),(5.80,z)], .0055, s)
        for x in (4.50, 5.10):          # entre les hublots
            for sz in (-1, 1): trait([(x-.11,AME+sz*.185),(x-.03,AME+sz*.150),(x,AME+sz*.085)], .009, s, [.3,1,.7]); trait([(x+.11,AME+sz*.185),(x+.03,AME+sz*.150),(x,AME+sz*.085)], .009, s, [.3,1,.7])
    lueur((1.32,-.30,.13), 1.2, .04)

def camo_D():
    '''La faience : les carreaux blancs de la station plaques sur l'ame, le courant luit dans les joints casses.'''
    M['FAIENCE'] = craquele('faience de station', (.66,.65,.60), usure=.35, rouille=.25); M['EMAIL'] = simple('email bleu', (.010,.035,.20), .16); pas, ph = .168, .079
    for s in (-1, 1):
        for x0, x1 in ((.64,2.00), (3.18,3.92)):
            boite(((x0+x1)/2,s*.0645,.1265), (x1-x0,.006,.306), M['VEINE'], 0, nom='joint')
            for j in range(4):
                z = .008+ph*j; x = x0-(pas/2 if j%2 else 0)
                while x < x1:
                    a, b = max(x, x0), min(x+pas, x1); x += pas; c = (a+b)/2
                    if b-a < .03 or (s < 0 and a > .90 and b < 1.76 and j in (1,2)) or random.random() < .035: continue
                    e = random.random() < .14; y = s*(max(flanc(z), .064)+.008)
                    boite((c, y, z), (b-a-.007,.020,ph-.007), M['FAIENCE'], .006, (random.uniform(-.04,.04)*e,random.uniform(-.06,.06)*e,0), 'carreau')
                    if e and b-a > .15: q = random.uniform(-.5,.5); cable([(c-pas*.42,y+s*.0105,z+q*.05),(c-.01,y+s*.0105,z-q*.04),(c+.03,y+s*.0105,z+.02),(c+pas*.42,y+s*.0105,z-q*.05)], .0030, M['VEINE'], nom='fele', res=1)
    boite((1.33,-.088,.126), (.90,.030,.158), M['CREME'], .010, nom='plaque'); boite((1.33,-.1005,.126), (.865,.012,.126), M['EMAIL'], .006, nom='plaque emaillee'); texte('HAUTE TENSION', (1.33,-.1075,.124), .110, M['CREME'], .003)
    for sx in (-1, 1): sphere(.010, (1.33+sx*.415,-.107,.126), M['LAITON'])
    for x in (.80, 1.80, 3.35): lueur((x,-.30,.12), .8, .05)

def camo_E():
    '''Choix retenu : l'acier noirci de la foudre (A), sans les eclairs.'''
    M['RAIL'] = fonte('rail noirci', (.055,.056,.062), nu=(.42,.42,.42), rouille=.45, usure=1.0, coul=.3, force=.5)

CAMOS = {'E': camo_E, '0': lambda: None, 'A': camo_A, 'B': camo_B, 'C': camo_C, 'D': camo_D}

def cables():
    if CHX['moteur'] != 'E': tuyau([(4.60,-.20,-.98),(4.76,-.26,-1.08),(4.90,-.34,-1.26),(5.14,-.38,-1.28),(5.28,-.36,-1.04),(5.28,-.27,-.50)], .062, 'GOMME')
    cable([(2.75,-.17,HAUT+.06),(3.02,-.29,HAUT+.05),(3.26,-.34,.44),(3.38,-.30,.24),(3.52,-.17,.13),(3.62,-.12,.13)], .05, M['TRESSE'], nom='alimentation')
    boite((3.70,-.105,.13), (.26,.05,.15), M['CONTACT'], .015, nom='cosse'); boulon_rail(3.76, -.13, .13, .055, .3)
    tour([(-.05,.075),(.06,.075),(.10,.055)], M['LAITON'], (2.74,-.16,HAUT+.06), n=6)

def cote_gauche():
    '''Les details du cote droit refaits a gauche (+Y), celui que le joueur voit. Appele en dernier : le cote droit valide ne bouge pas.'''
    C = -.90; P = lambda x, r, t: (x, -r*math.cos(t), C+r*math.sin(t))          # memes angles qu'a droite, y inverse
    # dynamo : pole, porte-balais, etincelles
    boite((3.91,.585,C), (.20,.10,.26), M['SARCELLE'], .03, nom='pole'); boulon_rail(3.91, .63, C, .055, .2)
    for t in (pi, pi-.62, pi+.62):
        for x in (3.33, 3.47):
            for r, d, m, b, n in ((.47,(.09,.12,.17),'LAITON',.012,'porte-balai'),(.375,(.06,.075,.08),'VIDE',.004,'charbon')):
                o = boite((0,0,0), d, M[m], b, nom=n); o.matrix_world = Matrix.Translation(P(x,r,t)) @ Matrix.Rotation(pi/2-t, 4, 'X')
            cable([P(x,.56,t), P(x-.04,.66,t+.05), P(x-.08,.64,t+.18), P(x-.06,.56,t+.24)], .016, M['FIL'], nom='tresse', res=8)
    for t, x in ((pi-.18,3.36),(pi+.36,3.45),(pi+.05,3.30)): arc(P(x,.37,t), P(x+.10,.40,t+.20), 5, .025, .005, 1)
    lueur(P(3.40,.62,pi), 3.5, .04)
    # bobines : bornes de porcelaine
    for x in (6.00, 6.47, 6.94): boite((x+.165,.50,.61), (.17,.14,.12), M['CERAM'], .02, (-.75,0,0), 'borne'); sphere(.035, (x+.165,.565,.675), M['LAITON'])
    # alimentation : second cable tresse, cosse
    cable([(2.75,.17,HAUT+.06),(3.02,.29,HAUT+.05),(3.26,.34,.44),(3.38,.30,.24),(3.52,.17,.13),(3.62,.12,.13)], .05, M['TRESSE'], nom='alimentation')
    boite((3.70,.105,.13), (.26,.05,.15), M['CONTACT'], .015, nom='cosse'); boulon_rail(3.76, .13, .13, .055, .3); tour([(-.05,.075),(.06,.075),(.10,.055)], M['LAITON'], (2.74,.16,HAUT+.06), n=6)
    # hublots : barreaux et perles
    for x in (4.20, 4.80, 5.40):
        for a in (x-.285, x+.285): sphere(.017, (a,.078,AME), M['LAITON'])
        for d in (-.09, .09): tour([(-.15,.010),(.15,.010)], M['NOIR'], (x+d,.055,AME), 'Z', n=10, nom='barreau')
    # pompe : tuyau de l'ampoule, boulons, etincelles
    tuyau([(4.95,.10,-1.13),(4.99,.22,-1.33),(5.13,.34,-1.36),(5.23,.37,-1.08),(5.235,.31,-.74),(5.24,.14,-.55)], .056, 'GOMME')
    boulon_rail(5.34, .17, -.37, .062, .2)
    for x in (5.68, 6.32, 6.96): boulon(x, .12, -.535, .034, 'VIF', .015)
    for x in (5.44, 7.00): boulon_rail(x, .12, -1.22, .046, .3)
    for a, b in (((5.50,.21,-.635),(5.36,.27,-.70)), ((6.10,.21,-.635),(6.26,.26,-.74)), ((6.58,.21,-.635),(6.80,.26,-.68))): arc(a, b, 5, .03, .007, 1)
    for x in (5.55, 6.10, 6.70): lueur((x,.36,-.68), 1.6, .04)
    # culasse et crosse : rivets, vis, boulons des lames
    rivets((2.02,-.33),(2.98,-.33), 5, .252, .028)
    for z in (.42, -1.02): vis(.485, .27, z, M['VIF'], M['VIDE'], .05)
    for p in ((1.80,-.40), (.60,-1.10)): boulon_rail(p[0], .23, p[1], .050, .3)
    for o in [o for o in bpy.context.scene.objects if o.name.startswith('etrier') and o.location.x < 2]:
        q = o.matrix_basis.to_3x3() @ Vector((0,0,1))
        for s in (-1, 1): v = o.location+q*s*(.058*3.5-.05); boulon(v.x, .235, v.z, .032, 'VIF', .02)
def p52A():
    matieres_patin(); M['LUEUR'] = lum('volt', VOLT, 2.8)
    CAMOS[CHX['camo']](); ENERGIES[CHX['energie']](); boite((3.26,0,HAUT+.001), (5.30,.23,.010), M['TABLE'], .004, nom='table de roulement')
    CROSSES[CHX['crosse']](); coffre(); eclisse(2.02, 3.16); MOTEURS[CHX['moteur']](); (PATINS[CHX['patin']] if CHX['moteur'] == 'E' else patin)(); bouche(); cables()
    hausse(3.60, HAUT); guidon(5.96 if CHX['bouche'] not in 'DE' else 5.6, .74 if CHX['bouche'] not in 'DE' else HAUT)
    if CHX['moteur'] == 'A': lueur((MOT[0],-.52,MOT[1]), 2.5, .05)
    cote_gauche()

F, B, H = (.10,-1,.12), (.75,-1,.22), (-.25,-1,.40)          # directions de camera : face, bouche, dessus arriere
DET = [((3.88,-.3,-.80),(.42,-1,.10),7.3),((7.55,0,.15),B,8.6),((6.0,-.1,-.82),(.28,-1,.03),6.6),((4.62,-.1,.16),(.34,-1,.16),6.0),((1.30,0,-.42),(-.34,-1,.10),8.0),((2.85,0,.10),(.12,-1,.10),10.0)]          # gros plans : point vise, direction, distance
if __name__ == '__main__':
    dossier, larg, ech, vues = sys.argv[sys.argv.index('--')+1:][:4]; vues = vues.split(','); larg = int(larg); t = time.time()
    try:
        part, _, liste = os.environ.get('PATIN_ESSAI', 'moteur:'+CHX['moteur']).partition(':')                                    # plusieurs lettres : une image par variante, en un seul lancement
        for lettre in liste:
            CHX[part] = lettre
            random.seed(int('52A'[:2])*10+ord('52A'[2])); vide(); p52A(); cible, cam, foc = cadrer(); V_ = []; fin = '-'+lettre if len(liste) > 1 else ''
            if 'hero' in vues: V_.append((cam, foc, os.path.join(dossier, 'hero%s.png' % fin)))
            for i, (p, d, dist) in enumerate(DET):
                if 'd%d'%(i+1) in vues: V_.append((Vector(p)+Vector(d).normalized()*dist, 72, os.path.join(dossier, 'd%d%s.png' % (i+1, fin)), p))
            gau = [v for v in vues if v in ('gauche','joueur')]          # cote gauche : scene en miroir devant le meme eclairage, puis image retournee ; a rendre a part, ne jamais exporter depuis ces vues
            if gau:
                S = Matrix.Diagonal((1,-1,1,1)); bpy.context.view_layer.update()
                for o in [o for o in bpy.context.scene.objects if o.parent is None]: o.matrix_world = S @ o.matrix_world
                bpy.context.view_layer.update()
                for v in gau: c, cm, fo = cadrer(**({} if v == 'gauche' else dict(d=(-10,-6.2,4.6)))); V_.append((cm, fo*(1.25 if v == 'joueur' else 1), os.path.join(dossier, v+fin+'.png'), c))
                if 'joueur' in gau: lueur(c+(cm-c)*.55+Vector((0,-3,3)), 1100, 1.5, (1,.93,.84))
            studio(cible, V_, int(ech), (larg, larg*9//16)); print('ARME 52A', lettre, 'ok %.0f s' % (time.time()-t), 'objets', len(bpy.context.scene.objects), flush=True)
            for v in gau:
                import numpy as np; im = bpy.data.images.load(os.path.join(dossier, v+fin+'.png')); w, h = im.size; a = np.empty(w*h*4, 'f'); im.pixels.foreach_get(a)
                im.pixels.foreach_set(a.reshape(h,w,4)[:,::-1].ravel()); im.update(); im.save()
    except Exception: print('ECHEC', flush=True); traceback.print_exc(); sys.stderr.flush(); sys.exit(1)
