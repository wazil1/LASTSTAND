# 57B, point 1 : quatre silhouettes au choix (A, B, C, D). Appele par arme.py avec les vues sA, sB, sC, sD.
from textures import *
from textures import _ecrit, _face
FEU = (1,.15,.004)

# ---------- outils ----------
def rouvrir(m):
    g = G.__new__(G); g.m = m; g.t = m.node_tree; g.p = g.t.nodes.get('Principled BSDF'); g.pos = g.n('ShaderNodeNewGeometry'); return g
def braise(m, x0, x1, force=5, ech=7):
    """Fissures incandescentes qui s'ouvrent vers la bouche (de x0 a x1)."""
    g = rouvrir(m); av = g.rampe(axe(g,0), x0, x1); b = g.bruit(3, 6, .6)
    fi = g.op('SUBTRACT', 1., g.rampe(cellules(g, ech, True), .0, .075)); fi = g.op('MULTIPLY', fi, g.rampe(b, .38, .58))
    e = g.op('MULTIPLY', fi, g.op('POWER', av, 1.6)); c = degrade(g, e, [(0,(0,0,0)),(.25,(.5,.02,.0)),(.6,(1,.16,.005)),(1,(1,.5,.08))])
    g.l(c, g.p.inputs['Emission Color']); g.p.inputs['Emission Strength'].default_value = force; return m
def nouveaux(f):
    a = set(bpy.context.scene.objects); f(); bpy.context.view_layer.update(); return [o for o in bpy.context.scene.objects if o not in a]
def deplacer(f, mat):
    for o in nouveaux(f): o.matrix_world = mat @ o.matrix_world
def tige(a, b, r=.05, mat='ACIER'): return cable([a, tuple((Vector(a)+Vector(b))/2), b], r, M[mat], nom='tige')
def cordon(x, r, y=0, z=0, e=.022):
    soudure([(x, y+r*math.cos(2*pi*k/28), z+r*math.sin(2*pi*k/28)) for k in range(29)], e)
def bouteille(x0, x1, r, y, z, mat, txt, t=.24, tx=None, petit=None, enc='CREME'):
    """Vraie bouteille de gaz : pied, corps droit, epaule ronde, col a pas de vis."""
    p = [(x0,r*.80),(x0+.02,r*.93),(x0+.08,r)]+[(x1-.05-r*.85+r*.85*math.sin(a), r*.34+r*.66*math.cos(a)) for a in [k*pi/20 for k in range(11)]]+[(x1,r*.34)]
    tour(p, M[mat], (0,y,z), n=72, nom='bouteille'); tour([(x0-.05,r*.98),(x0+.06,r*1.03),(x0+.16,r*1.03),(x0+.18,r)], M['NOIR'], (0,y,z), nom='pied'); cordon(x0+.185, r, y, z, .013)
    tour([(x1-.03,r*.42),(x1+.05,r*.42),(x1+.06,r*.38)], M['LAITON'], (0,y,z), n=8, nom='col')
    tx = tx if tx is not None else (x0+x1-r)/2
    texte(txt, (tx, y-r+.012, z), t, M[enc], .022)
    if petit: _ecrit(petit, (tx, y-r+.004, z-t*.78), .06, M['PAPIER'], prof=.012)
def robinet(x, y, z, coul, r=.13):
    tour([(-.12,.085),(.02,.085)], M['LAITON'], (x,y,z), n=6); sphere(r, (x+.08,y,z), M['LAITON']); tour([(.10,.075),(.30,.075)], M['LAITON'], (x,y,z), n=6)
    molette(x+.08, y-r*.9, z, r*.95, .09, coul)
def ecran(x0, x1, r, mat, n=10, m=4, e=.03, y=0, z=0):
    """Manchon a vraies fentes, decale une rangee sur deux."""
    bm = bmesh.new(); X = [x0, x0+.07]; L = (x1-x0-.14)/m
    for k in range(m): X += [x0+.07+k*L+L*.74, x0+.07+(k+1)*L]
    X.append(x1); S = n*8; V_ = [[bm.verts.new((x, y+r*math.cos(2*pi*a/S), z+r*math.sin(2*pi*a/S))) for a in range(S)] for x in X]
    for i in range(len(X)-1):
        for a in range(S):
            if i % 2 == 1 and i < len(X)-2 and ((a+4*((i//2) % 2)) % 8) < 4: continue
            bm.faces.new((V_[i][a], V_[i][(a+1)%S], V_[i+1][(a+1)%S], V_[i+1][a]))
    o = depuis_bm(bm, 'ecran', M[mat]); s = o.modifiers.new('ep','SOLIDIFY'); s.thickness = e; s.offset = -1
    b = o.modifiers.new('b','BEVEL'); b.width = .006; b.segments = 2; b.limit_method = 'ANGLE'
    for x in (x0, x1): tore(r-.005, .026, M[mat], (x,y,z))
def griffes(x, r, n, L=.62, h=.17, ep=.10, a0=0, mat='NOIR', serre=.1, y=0, z=0):
    """Crocs forges, epais, courbes vers l'avant."""
    for k in range(n):
        p = lisse([(x-.22,r-.03),(x-.20,r+h*.55),(x+.05,r+h),(x+L*.55,r+h*.85),(x+L,r-serre),(x+L*.55,r+h*.18),(x+.12,r-.02)], 6)
        o = profil(p, ep, M[mat], 'griffe', bev=.022); o.matrix_world = Matrix.Translation((0,y,z)) @ Matrix.Rotation(2*pi*k/n+a0, 4, 'X')
def buse(x, r, n=6, y=0, z=0, L=.34):
    """Tete de chalumeau : bloc laiton, couronne de trous, trou central, dards bleus."""
    tour([(-.10,r*1.05),(0,r*1.12),(L*.45,r*1.12),(L*.5,r),(L*.9,r*.86),(L,r*.78)], M['LAITON'], (x,y,z), n=48, nom='buse')
    q = [(0,0,.30)]+[(r*.52*math.cos(2*pi*k/n), r*.52*math.sin(2*pi*k/n), .20) for k in range(n)]
    for a, b, s in q:
        tour([(0,r*s),(.012,r*s)], M['VIDE'], (x+L-.004,y+a,z+b), n=20)
        tour(courbe([(0,r*s*.75),(.05,r*s*.9),(.12+.3*s,r*s*.45),(.20+.75*s,.002)]), M['DARD'], (x+L+.004,y+a,z+b), n=16, nom='dard')
def chassis_plaque(pts, l, mat='ACIER', trous=(), y=0):
    """Deux flasques d'acier et une ame plus etroite : un corps d'un seul tenant."""
    profil(pts, l*.62, M['NOIR'], 'ame', y=y, bev=.02)
    for s in (-1,1): profil(pts, .055, M[mat], 'flasque', y=y+s*l/2, bev=.016)
    for x, z in trous: boulon(x, y-l/2-.027, z, .045)
def manche(x0, x1, r, z=0, y=0):
    """Poignee avant ronde, cuir enroule serre."""
    tour(courbe([(x0,r*.85),(x0+.08,r*1.08),((x0+x1)/2,r),(x1-.08,r*1.08),(x1,r*.85)]), M['BOIS'], (0,y,z)); n = int((x1-x0-.24)/.055)
    for k in range(n): tore(r*1.02, .032, M['CUIR'], (x0+.14+k*.055,y,z), (0,.06,0))
def pistolet(x, z, d=.46): poignee(x, z); pontet(x+d, z)
def mat57():
    matieres_pro(CUIVRE=patine('cuivre', (.46,.15,.065), .3, nu=(.92,.48,.28)), LAITON=patine('laiton suie', (.42,.24,.07), .15, nu=(.88,.66,.32)), BOIS=noyer('hetre gras', (.16,.07,.028), coat=.3), GRIP=noyer('hetre quadrille', (.15,.065,.026), quad=True),
      NOIR=fonte('fonte', rouille=.6), ACIER=brosse('acier soude', (.16,.16,.16), .36, rouille=.75), BRIQUE=peinture('rouge gaz', (.36,.024,.012), (.20,.17,.13), rouille=1., usure=1.25), SARCELLE=peinture('bleu gaz', (.014,.10,.135), (.22,.20,.15), rouille=1., usure=1.25))
    M['DARD'] = lum('dard bleu', (.05,.25,1), 4); M['BRULE'] = bleui('metal brule', 4.2, 6.9, (.13,.12,.12)); M['FLASH'] = lum('coeur', FEU, 5)

# ---------- A : le fusil ----------
def sA():
    crosse_bois(1.45, .02, 'cuir'); braise(M['BRULE'], 5.2, 6.7)
    chassis_plaque([(1.30,.22),(1.42,.32),(4.55,.32),(4.75,.20),(4.75,-.14),(4.55,-.26),(3.3,-.26),(3.1,-.40),(1.6,-.40),(1.30,-.30)], .56, trous=((1.62,.18),(3.0,.18),(4.5,.02),(1.75,-.26)))
    bouteille(1.35, 4.15, .30, 0, .68, 'SARCELLE', 'OXYGÈNE', .25, 2.75, 'O2  150 BAR'); [collier(x, .30, .68, l=.11) for x in (1.9,3.62)]; [boite((x,0,.36),(.13,.34,.10),M['NOIR'],.02) for x in (1.9,3.62)]
    robinet(4.24, 0, .68, 'SARCELLE'); tuyau([(4.54,0,.68),(4.86,0,.68),(5.02,0,.46),(5.04,0,.20)], .06, 'CUIVRE')
    bouteille(3.35, 4.75, .40, 0, -.72, 'BRIQUE', '57', .46, 3.95); [collier(x, .40, -.72, l=.10) for x in (3.60,4.28)]; [boite((x,0,-.30),(.12,.42,.14),M['NOIR'],.02) for x in (3.60,4.28)]
    robinet(4.84, 0, -.72, 'BRIQUE'); tuyau([(5.14,0,-.72),(5.36,0,-.68),(5.42,0,-.45),(5.36,0,-.16)], .06, 'CUIVRE')
    pistolet(2.10, -.40); manometre(2.45, -.31, -.03, .23, 2.3); molette(3.15, -.31, .02, .10, .08, 'CUIVRE')
    tour([(4.70,.30),(4.76,.34),(5.0,.34),(5.06,.28)], M['LAITON'], n=8); tube(5.0, 6.3, .185, .03, M['BRULE']); ecran(5.12, 6.10, .275, 'ACIER', 9, 4); cordon(5.10, .27)
    griffes(6.12, .24, 5, .66, .17, .10, pi/2); buse(6.20, .20); guidon(5.95, .29)

# ---------- B : le canon ----------
def sB():
    crosse_metal(1.35, .12, .55); braise(M['BRULE'], 4.6, 6.6, 6, 5); braise(M['ACIER2'], 5.2, 7.0, 4, 5)
    for y in (0,): bouteille(1.35, 3.85, .36, y, .50, 'SARCELLE', 'OXYGÈNE', .27, 2.45, 'O2  150 BAR'); bouteille(1.35, 3.85, .36, y, -.26, 'BRIQUE', 'ACÉTYLÈNE', .27, 2.45, 'C2H2  15 BAR')
    for x in (1.78,3.22):
        for z in (.50,-.26): collier(x, .36, z, l=.13)
    for y in (-.40,.40): tige((1.40,y,.12), (4.50,y,.12), .045)
    chassis_plaque([(1.55,-.60),(4.55,-.60),(4.55,-.80),(3.9,-.86),(1.75,-.86),(1.55,-.76)], .46, trous=((1.8,-.72),(3.6,-.72)))
    robinet(3.94, 0, .50, 'SARCELLE', .14); robinet(3.94, 0, -.26, 'BRIQUE', .14); pistolet(2.05, -.80)
    tour([(4.22,.40),(4.28,.70),(4.36,.76),(4.60,.76),(4.66,.70)], M['NOIR'], (0,0,.10), nom='culot'); tour([(4.10,.30),(4.24,.42)], M['LAITON'], (0,0,.10)); ecrous([(4.0+k*.0,0) for k in range(0)], 0)
    for k in range(10): t = 2*pi*k/10; tour([(4.20,.05),(4.30,.045)], M['VIF'], (0,.56*math.cos(t),.10+.56*math.sin(t)), n=6)
    tube(4.6, 6.35, .56, .05, M['BRULE'], 0, .10); ecran(4.68, 6.15, .72, 'ACIER2', 14, 4, .04, 0, .10)
    pavillon([(6.05,.70),(6.25,.74),(6.45,.72),(6.62,.66)], .09, 'NOIR', .10); griffes(6.45, .66, 8, .62, .16, .13, pi/8, serre=.06, z=.10)
    tour([(6.0,.56),(6.05,.56)], M['FLASH'], (0,0,.10)); [buse(6.02, .15, 5, .33*math.cos(t), .10+.33*math.sin(t), .30) for t in [2*pi*k/6 for k in range(6)]]; buse(6.05, .17, 5, 0, .10, .34)
    manometre(4.45, -.52, .72, .26, 2.4); tige((4.45,-.44,.72), (4.45,-.1,.62), .05, 'LAITON')
    boite((4.95,0,-.70), (.62,.30,.14), M['NOIR'], .03); deplacer(lambda: manche(0, .85, .15), Matrix.Translation((4.95,0,-.74)) @ Matrix.Rotation(pi/2-.15, 4, 'Y')); anse(2.0, 3.6, .84, .34)

# ---------- C : la bouteille penchee ----------
def sC():
    braise(M['BRULE'], 4.4, 6.6)
    crosse_sciee(1.95, .10, 'cuir')
    chassis_plaque([(1.80,.44),(2.05,.56),(4.25,.56),(4.55,.42),(4.55,-.20),(4.25,-.38),(3.2,-.44),(1.95,-.44),(1.80,-.30)], .62, trous=((2.05,.36),(2.05,-.26),(4.32,.34),(4.32,-.18)))
    pistolet(2.02, -.44); manometre(2.62, -.34, .08, .25, 2.3); plaque(3.52, .16, .62, .30, -.345, ['SOUDEUR','N° 57'], t=.10)
    def acet():
        bouteille(0, 1.75, .40, 0, 0, 'BRIQUE', 'ACÉTYLÈNE', .25, .74, 'C2H2  15 BAR'); [collier(x, .40, 0, l=.12) for x in (.32,1.16)]
    acet_ = nouveaux(acet)
    for o in acet_:
        if o.type == 'FONT': o.rotation_euler = (pi/2, pi, 0)
    bpy.context.view_layer.update()
    for o in acet_: o.matrix_world = Matrix.Translation((4.55,0,-1.95)) @ Matrix.Rotation(-(pi-1.02), 4, 'Y') @ o.matrix_world
    bouteille(2.30, 4.30, .22, 0, .84, 'SARCELLE', 'OXYGÈNE', .20, 3.2); [collier(x, .22, .84, l=.10) for x in (2.62,3.86)]; robinet(4.38, 0, .84, 'SARCELLE', .12); tuyau([(4.66,0,.84),(4.92,0,.82),(5.0,0,.72),(4.98,0,.56)], .055, 'CUIVRE')
    for y, z in ((0,.36),(0,-.11)):
        tour([(4.45,.20),(4.50,.235),(4.78,.235),(4.84,.19)], M['LAITON'], (0,y,z), n=8); tube(4.75, 6.35, .165, .03, M['BRULE'], y, z); ecran(4.90, 5.95, .205, 'ACIER', 7, 4, .025, y, z)
        griffes(6.16, .185, 4, .50, .13, .09, pi/4, y=y, z=z); buse(6.22, .16, 5, y, z, .30)
    boite((6.02,0,.125), (.16,.50,.98), M['NOIR'], .05); [boulon(6.02, -.25, z, .035) for z in (.53,-.28)]; garde_main(4.72, 5.80, -.66, -.30, .44)

# ---------- D : la bouteille-crosse ----------
def sD():
    braise(M['BRULE'], 4.6, 6.5)
    bouteille(.25, 2.75, .43, 0, .08, 'SARCELLE', 'OXYGÈNE', .33, 1.42, 'O2  150 BAR'); [collier(x, .43, .08, l=.14) for x in (.72,2.16)]
    profil([(.26,.56),(.10,.60),(.02,.46),(.06,-.44),(.16,-.56),(.30,-.48)], .74, M['CUIR'], 'couche', bev=.08, seg=5)
    chassis_plaque([(.70,-.36),(2.1,-.36),(2.45,-.30),(3.0,.42),(4.05,.42),(4.25,.28),(4.25,-.24),(4.05,-.38),(3.2,-.44),(2.6,-.58),(.85,-.56)], .56, trous=((.95,-.46),(3.15,.24),(4.02,.24),(4.02,-.20)))
    robinet(2.86, 0, .08, 'SARCELLE', .13); pistolet(2.50, -.50); manometre(3.55, -.31, .02, .25, 2.3)
    # trois tubes en triangle, comme un vrai chalumeau coupeur, et la longue gachette de coupe dessus
    for y, z in ((0,.24),(-.17,-.05),(.17,-.05)): tour([(4.18,.12),(4.40,.12)], M['LAITON'], (0,y,z), n=6); tube(4.3, 6.2, .105, .02, M['BRULE'], y, z)
    for x in (4.95,5.85): tour([(x-.06,.30),(x-.04,.34),(x+.04,.34),(x+.06,.30)], M['NOIR'], (0,0,.05), n=6)
    cable([(3.25,0,.44),(3.15,0,.66),(3.5,0,.78),(4.4,0,.68),(4.95,0,.36)], .055, M['LAITON'], [1,1,1.2,1,.8], 'levier'); tour([(3.5,.09),(4.35,.08)], M['CUIR'], (0,0,.0)).matrix_world = Matrix.Translation((0,0,1.17)) @ Matrix.Rotation(.115, 4, 'Y')
    bouteille(4.15, 5.65, .29, 0, -.62, 'BRIQUE', '57', .36, 4.75); [collier(x, .29, -.62, l=.10) for x in (4.38,5.18)]; [boite((x,0,-.30),(.10,.30,.16),M['NOIR'],.02) for x in (4.38,5.18)]; robinet(5.74, 0, -.62, 'BRIQUE', .11); tuyau([(6.0,0,-.62),(6.22,0,-.58),(6.26,0,-.40),(6.22,0,-.12)], .05, 'CUIVRE')
    def tete():
        tour([(-.22,.30),(-.16,.36),(.20,.36),(.28,.28)], M['LAITON'], n=8); griffes(.32, .25, 5, .62, .16, .10, pi/2); buse(.30, .22, 6, 0, 0, .34)
    deplacer(tete, Matrix.Translation((6.25,0,.06)) @ Matrix.Rotation(.16, 4, 'Y')); cordon(6.03, .30, 0, .05)

# ---------- E : melange B + D (choix de l'utilisateur) ----------
def tambour(x, z=.10, bouche=None):
    """Tambour perce de la B : culot boulonne, chambre en braise, sept buses, crocs. x = arriere du culot."""
    tour([(x,.40),(x+.06,.70),(x+.14,.76),(x+.38,.76),(x+.44,.70)], M['NOIR'], (0,0,z), nom='culot'); tour([(x-.10,.34),(x+.02,.44)], M['LAITON'], (0,0,z), nom='bague')
    for k in range(10): t = 2*pi*k/10; tour([(x-.02,.05),(x+.08,.045)], M['VIF'], (0,.57*math.cos(t),z+.57*math.sin(t)), n=6, nom='boulon')
    tube(x+.38, x+2.13, .56, .05, M['BRULE'], 0, z); ecran(x+.46, x+1.93, .72, 'ACIER2', 14, 4, .04, 0, z)
    if bouche: return bouche(x, z)
    pavillon([(x+1.83,.70),(x+2.03,.74),(x+2.23,.72),(x+2.40,.66)], .09, 'NOIR', z); griffes(x+2.23, .66, 8, .62, .16, .13, pi/8, serre=.06, z=z)
    tour([(x+1.78,.56),(x+1.83,.56)], M['FLASH'], (0,0,z)); [buse(x+1.80, .15, 5, .33*math.cos(t), z+.33*math.sin(t), .30) for t in [2*pi*k/6 for k in range(6)]]; buse(x+1.83, .17, 5, 0, z, .34)
def sE(bouche=None):
    X = 4.98; braise(M['BRULE'], 4.0, X+2.1, 6, 5); braise(M['ACIER2'], X+.9, X+2.8, 4, 5)
    # arriere : la grosse bouteille s'epaule
    bouteille(.25, 2.80, .46, 0, .08, 'SARCELLE', 'OXYGÈNE', .36, 1.44, 'O2  150 BAR'); [collier(x, .46, .08, l=.15) for x in (.72,2.18)]
    profil([(.26,.60),(.10,.64),(.02,.48),(.06,-.46),(.16,-.60),(.30,-.52)], .78, M['CUIR'], 'couche', bev=.08, seg=5)
    # corps d'un seul tenant, qui file sous les tubes jusqu'au culot
    chassis_plaque([(.70,-.38),(2.15,-.38),(2.50,-.32),(3.02,.42),(4.02,.42),(4.20,.28),(4.20,-.26),(4.30,-.36),(X+.10,-.36),(X+.10,-.60),(2.6,-.60),(.85,-.58)], .58, trous=((.95,-.48),(3.17,.24),(4.00,.24),(4.86,-.48),(3.62,-.48)))
    robinet(2.91, 0, .08, 'SARCELLE', .13); pistolet(2.50, -.61); manometre(3.62, -.32, .02, .27, 2.4)
    # trois tubes en braise entre le corps et le tambour
    for y, z in ((0,.30),(-.19,-.02),(.19,-.02)): tour([(4.12,.145),(4.34,.145)], M['LAITON'], (0,y,z), n=6); tube(4.2, X+.02, .12, .02, M['BRULE'], y, z)
    tambour(X, bouche=bouche)
    # petite bouteille d'acetylene au-dessus, son tuyau plonge dans le culot
    bouteille(2.72, 4.22, .29, 0, .80, 'BRIQUE', '57', .38, 3.36); [collier(x, .29, .80, l=.11) for x in (3.02,3.76)]; [boite((x,0,.47),(.13,.34,.12),M['NOIR'],.02) for x in (3.10,3.76)]
    robinet(4.30, 0, .80, 'BRIQUE', .12); tuyau([(4.58,0,.80),(4.84,0,.84),(5.14,0,.97),(5.24,0,.80)], .055, 'CUIVRE')
    # levier de coupe, qui sert aussi d'anse
    cable([(2.72,0,.44),(2.50,0,.74),(2.62,0,1.18),(3.2,0,1.36),(4.4,0,1.28),(5.26,0,1.06),(5.36,0,.80)], .055, M['LAITON'], [1,1,1.1,1.1,1,.95,.95], 'levier')
    tour([(-.55,.085),(-.50,.10),(.50,.10),(.55,.085)], M['CUIR']).matrix_world = Matrix.Translation((3.72,0,1.345)) @ Matrix.Rotation(.07, 4, 'Y')
    boite((4.62,0,-.63), (.36,.32,.10), M['NOIR'], .02); deplacer(lambda: manche(0, .85, .155), Matrix.Translation((4.62,0,-.64)) @ Matrix.Rotation(pi/2-.12, 4, 'Y'))

NOMS = dict(sA=sA, sB=sB, sC=sC, sD=sD, sE=sE)
def construire(n):
    mat57(); M['ACIER2'] = brosse('acier brule', (.13,.125,.12), .4, rouille=.7); NOMS[n]()
