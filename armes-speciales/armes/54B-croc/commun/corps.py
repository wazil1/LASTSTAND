# Partie 4 du Croc : le corps. Quatre propositions (A porte de chambre froide, B tete de boeuf, C groupe froid, D couperet).
from textures import *
from textures import _ecrit
from glaces import fondre

BRUT = [(1.95,-.40),(2.02,.18),(2.2,.40),(2.5,.50),(3.45,.50),(3.62,.44),(3.62,-.44),(3.3,-.50),(2.3,-.50)]
def arrondi(x0, x1, z0, z1, r, n=7):
    p = []
    for cx, cz, a0 in ((x1-r,z1-r,0),(x0+r,z1-r,90),(x0+r,z0+r,180),(x1-r,z0+r,270)):
        for k in range(n): a = math.radians(a0+90*k/(n-1)); p.append((cx+r*math.cos(a), cz+r*math.sin(a)))
    return p
def scene_(): return list(bpy.context.scene.objects)
def miroir(objs, garder=lambda o: True):
    """Copie de l'autre cote (+Y) les objets qui n'existent que du cote visible."""
    bpy.context.view_layer.update(); S = Matrix.Diagonal((1,-1,1,1))
    for o in objs:
        if garder(o): d = o.copy(); bpy.context.scene.collection.objects.link(d); d.matrix_world = S @ o.matrix_world
def dos(objs, x):
    """Demi-tour autour de la verticale en x : pour les plaques gravees, qui restent lisibles a gauche."""
    bpy.context.view_layer.update(); R = Matrix.Translation((x,0,0)) @ Matrix.Rotation(pi,4,'Z') @ Matrix.Translation((-x,0,0))
    for o in objs: o.matrix_world = R @ o.matrix_world
def dessus():
    """Bande de visee et cran de mire pose dessus (rien ne flotte)."""
    profil([(2.35,.50),(2.42,.60),(3.5,.60),(3.6,.50)], .2, M['NOIR'], 'bande', bev=.02)
    boite((2.62,0,.625), (.26,.15,.06), M['ACIER'], .012, nom='pied de mire')
    for s in (-1,1): boite((2.56,s*.048,.685), (.05,.040,.09), M['NOIR'], .008, nom='cran de mire')
    for k in range(7): boite((2.86+k*.085,0,.60), (.03,.205,.03), M['VIDE'], 0, nom='strie')
def lettres(s, x, y, z, t, col, met=0, prof=.005): return texte(s, (x,y,z), t, simple('lettres '+s, col, .5, met), prof)
def raccord():
    """Depart des deux tubes de froid quand le manometre n'est pas la."""
    boite((3.34,-.355,.27), (.17,.13,.24), M['LAITON'], .025, nom='raccord'); boulon(3.34, -.42, .27, .036, L=.01)

def corps_A():
    """La porte de chambre froide : email creme, joint de caoutchouc, charnieres et gros levier de glaciere."""
    profil(BRUT, .60, M['SARCELLE'], 'carcasse', bev=.045); M['CREME'] = peinture('email ecaille', (.50,.45,.32), usure=1.5, rouille=1., coul=.9)
    for s in (-1,1):
        profil(arrondi(2.17,3.30,-.40,.40,.10), .06, M['GOMME'], 'joint de porte', y=s*.315, bev=.02)
        profil(arrondi(2.20,3.27,-.37,.37,.09), .10, M['CREME'], 'porte', y=s*.335, bev=.028); profil(arrondi(2.42,3.02,-.27,.27,.06), .03, M['CREME'], 'panneau', y=s*.388, bev=.012)
        for z in (.235,-.235):
            profil([(2.15,z-.055),(2.15,z+.055),(2.46,z+.042),(2.55,z),(2.46,z-.042)], .035, M['VIF'], 'penture', y=s*.402, bev=.010); tour([(-.085,.045),(.085,.045)], M['VIF'], (2.15,s*.375,z), 'Z', n=24, nom='gond')
            for x in (2.27,2.41): vis(x, s*.418, z, M['VIF'], M['VIDE'], .024)
        for x, w in ((3.11,.13),(3.40,.14)): profil(arrondi(x-w/2,x+w/2,-.27,.12,.045), .06, M['VIF'], 'platine de levier', y=s*(.39 if x < 3.2 else .33), bev=.015)
        for x, z in ((3.11,.075),(3.11,-.225),(3.40,-.225)): vis(x, s*(.418 if x < 3.2 else .358), z, M['VIF'], M['VIDE'], .026)
    tour([(-.06,.062),(.08,.062),(.10,.045)], M['ACIER'], (3.17,-.43,-.03), 'Y', n=32, nom='pivot du levier'); boite((3.28,-.445,-.03), (.26,.045,.06), M['VIF'], .012, nom='pene')
    cable([(3.17,-.50,.03),(3.17,-.525,-.10),(3.165,-.545,-.28),(3.16,-.545,-.46),(3.16,-.535,-.53)], .042, M['VIF'], [1.0,.85,1.15,1.65,1.15], 'levier de glaciere')
    lettres('HALLES', 2.72, -.405, .12, .165, (.012,.085,.10)); lettres('N°3', 2.72, -.405, -.09, .21, (.30,.022,.014)); dessus()

def corps_B():
    """La tete de boeuf : enseigne doree de boucherie en relief sur une bascule de fusil arrondie."""
    profil(lisse([(1.95,-.36),(1.98,.20),(2.22,.43),(2.7,.50),(3.45,.50),(3.62,.36),(3.62,-.36),(3.40,-.50),(2.7,-.52),(2.25,-.49)],5), .58, M['NOIR'], 'bascule', bev=.07, seg=5)
    dor = patine('dorure usee', (.34,.20,.055), .75, nu=(.80,.56,.22), usure=1.0)
    for s in (-1,1):
        profil(lisse([(2.16,-.30),(2.14,.10),(2.34,.34),(2.8,.41),(3.26,.38),(3.44,.12),(3.42,-.22),(3.2,-.42),(2.5,-.42)],6), .05, M['BRONZE'], 'platine', y=s*.295, bev=.018, seg=3)
        profil(lisse([(2.22,-.27),(2.20,.09),(2.37,.30),(2.8,.36),(3.22,.33),(3.38,.10),(3.36,-.20),(3.17,-.37),(2.53,-.37)],6), .05, M['NOIR'], 'fond', y=s*.302, bev=.012)
    c = Vector((2.79,-.335,.055)); bpy.context.view_layer.update(); ob = []
    def b(x, z, r, e, y=0): ob.append(sphere(r, c+Vector((x,y,z)), dor, e))
    b(0,.10,.150,(1.05,.62,.80)); b(0,-.02,.120,(.92,.72,1.15),-.015); b(0,-.16,.092,(.95,.80,1.1),-.022); b(0,-.255,.098,(1.12,.80,.72),-.030)
    for s in (-1,1):
        b(s*.088,.045,.050,(1.1,.8,.75),-.045); b(s*.060,-.262,.042,(1,.9,.8),-.075); b(s*.075,-.10,.050,(.7,.8,1.5),-.012)
        ob.append(cable([c+Vector(p) for p in ((s*.12,.0,.10),(s*.21,-.02,.105),(s*.30,-.02,.055))], .042, dor, [.8,1.2,.1]))
    bpy.context.view_layer.update(); fondre(ob, dor, .008, 'tete de boeuf')
    for s in (-1,1):
        o = sphere(.044, c+Vector((s*.092,-.070,.040)), M['VIDE'], (1.15,.62,.70)); o.rotation_euler = (0,s*.45,0); sphere(.013, c+Vector((s*.092,-.094,.036)), lum('oeil froid', (.10,.55,1), 5)); cable([c+Vector(p) for p in ((s*.02,-.085,.045),(s*.085,-.095,.085),(s*.15,-.05,.105))], .026, dor, [.6,1.2,.5], 'arcade'); sphere(.017, c+Vector((s*.047,-.142,-.255)), M['VIDE'], (1.2,.6,.8))
        cable([c+Vector(p) for p in ((s*.09,-.02,.17),(s*.20,-.045,.20),(s*.34,-.055,.175),(s*.455,-.065,.215),(s*.49,-.085,.33))], .043, M['POINTE'], [1.15,1.05,.85,.5,.03], 'corne', res=20)
        cable([c+Vector(p) for p in ((s*.13,.01,-.30),(s*.30,.0,-.31),(s*.46,.0,-.20),(s*.50,.0,-.05),(s*.42,.0,.02),(s*.35,.0,-.05),(s*.39,.0,-.12),(s*.44,.0,-.07))], .014, dor, [.4,1,1.2,1,1,.9,.8,.5], 'rinceau', res=16)
        cable([c+Vector(p) for p in ((s*.30,.0,-.30),(s*.36,.0,-.24),(s*.30,.0,-.17),(s*.24,.0,-.21),(s*.27,.0,-.25))], .012, dor, [.5,1,1,.9,.4], 'rinceau', res=16)
    boite((2.79,-.335,-.405), (.80,.035,.13), dor, .02, nom='bandeau'); lettres('HALLES N°3', 2.79, -.355, -.405, .115, (.02,.014,.008)); raccord(); dessus()
    for x, z in ((2.30,-.02),(3.30,.28)): boulon(x, -.325, z, .030, L=.006)

def corps_C():
    """Le groupe froid : un compresseur a nu dans un bati, volant, courroie, bielle et cylindre a ailettes."""
    profil(BRUT, .16, M['NOIR'], 'ame', bev=.03); S = M['SARCELLE']
    for s in (-1,1):
        profil([(1.96,.10),(2.02,.18),(2.2,.40),(2.5,.50),(3.45,.50),(3.62,.44),(3.62,.33),(3.44,.38),(2.53,.38),(2.28,.30),(2.12,.08)], .10, S, 'longeron haut', y=s*.25, bev=.02)
        profil([(1.95,-.40),(1.97,-.20),(2.10,-.26),(2.34,-.37),(3.28,-.37),(3.62,-.31),(3.62,-.44),(3.3,-.50),(2.3,-.50)], .10, S, 'longeron bas', y=s*.25, bev=.02)
        for x, w, zc, h in ((2.02,.12,-.05,.66),(3.55,.13,-.02,.80)): boite((x,s*.25,zc), (w,.10,h), S, .02, nom='montant')
    av = scene_()
    for x, z in ((2.02,.10),(2.02,-.28),(3.55,.28),(3.55,-.36),(2.62,.44),(3.0,.44),(2.62,-.435),(3.0,-.435)): boulon(x, -.30, z, .028, L=.008)
    x, z, R = 2.46, -.02, .325
    tour([(-.05,R-.05),(-.05,R),(-.02,R),(0,R-.03),(.02,R),(.05,R),(.05,R-.05)], M['NOIR'], (x,-.30,z), 'Y', 72, 'volant', ferme=True)
    for k in range(5): a = 2*pi*k/5+.3; boite((x+.16*math.cos(a),-.30,z+.16*math.sin(a)), (.26,.045,.065), M['NOIR'], .015, (0,-a,0), 'bras')
    tour([(-.06,.085),(.07,.085),(.10,.06)], M['LAITON'], (x,-.30,z), 'Y', 32, 'moyeu'); boulon(x, -.40, z, .032, L=.01)
    tour([(-.10,.18),(-.06,.21),(.0,.21)], M['ACIER'], (2.90,-.02,-.02)); tour([(0,.145),(.52,.145)], M['ACIER'], (2.94,-.12,-.02), nom='cylindre')
    ailettes(2.98, 3.40, .14, .235, 9, 'VIF', -.02, -.12); tour([(0,.17),(.05,.17),(.08,.12)], M['LAITON'], (3.42,-.12,-.02), nom='culasse')
    boite((2.74,-.375,-.02+.055), (.44,.040,.070), M['VIF'], .014, (0,-.10,0), 'bielle'); boulon(2.57, -.395, .06, .036, L=.012); tour([(0,.05),(.06,.05)], M['LAITON'], (2.93,-.34,.02), 'Y', 24, 'axe')
    tuyau([(3.46,-.26,-.12),(3.30,-.36,-.27),(2.95,-.36,-.29),(2.76,-.31,-.33),(2.70,-.25,-.42)], .028, bouts=False); tour([(-.03,.045),(.05,.045)], M['LAITON'], (3.46,-.26,-.12), 'Y', 6)
    miroir([o for o in scene_() if o not in av]); plaque(2.73, .315, .50, .13, -.315, ['HALLES N°3'], t=.085)
    av = scene_(); plaque(2.98, .315, .50, .13, -.315, ['HALLES N°3'], t=.085); dos([o for o in scene_() if o not in av], 2.98); dessus()

def corps_D():
    """Le couperet : une feuille de boucher geante rivetee sur chaque flanc, son manche court sur la crosse."""
    profil(BRUT, .60, M['NOIR'], 'carcasse', bev=.045)
    L_ = brosse('feuille de boucher', (.33,.34,.345), .20, (55,55,1.6), nu=(.75,.75,.73), rouille=.85, usure=1.1, coul=.5); fil = brosse('fil affute', (.40,.41,.42), .16, (1.5,55,55), nu=(.80,.80,.78), rouille=.45)
    for s in (-1,1):
        o = profil([(2.14,.02),(2.14,.26),(2.20,.36),(3.14,.41),(3.21,.37),(3.225,.28),(3.225,-.33),(2.27,-.33),(2.27,-.10),(2.22,-.02)], .05, L_, 'feuille', y=s*.335, bev=.014)
        profil([(3.223,-.31),(3.215,-.60),(3.06,-.655),(3.02,-.61),(2.98,-.665),(2.80,-.675),(2.775,-.645),(2.74,-.675),(2.50,-.665),(2.32,-.62),(2.272,-.54),(2.272,-.31)], .034, fil, 'fil', y=s*.335, bev=.011, seg=1)
        tour([(0,.062),(.004,.062)], M['VIDE'], (3.08,s*.361,.25), 'Y', 32, 'oeillet'); tore(.066, .010, M['ACIER'], (3.08,s*.362,.25), (0,0,pi/2), 'bord'); boite((2.17,s*.335,.12), (.10,.115,.27), M['VIF'], .02, (0,-.12,0), 'mitre')
        m = profil(lisse([(2.20,.24),(2.18,-.02),(1.85,-.10),(1.45,-.24),(1.16,-.42),(1.04,-.38),(1.10,-.20),(1.42,-.02),(1.82,.18)],6), .10, M['BOIS'], 'manche', y=s*.315, bev=.035, seg=4)
        for x, z in ((2.03,.07),(1.68,-.05),(1.32,-.21)): tour([(0,.040),(.012,.038),(.020,.022)], M['LAITON'], (x,s*.362,z), 'Y', 24, 'rivet laiton')
        for x, z in ((2.38,.25),(3.10,-.20)): boulon(x, s*.362, z, .034, L=.012)
    lettres('HALLES N°3', 2.70, -.361, .08, .165, (.018,.016,.014), 0, .002); _ecrit('ACIER FONDU - PARIS', (2.70,-.361,-.06), .062, simple('poincon', (.02,.018,.016), .6)); raccord(); dessus()

CORPS = dict(A=corps_A, B=corps_B, C=corps_C, D=corps_D)
