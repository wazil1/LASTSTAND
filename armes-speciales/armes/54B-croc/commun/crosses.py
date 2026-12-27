# Partie 5 du Croc : crosse et poignee. Quatre propositions (A manche de couteau, B os, C fer forge, D pistolet).
from textures import *
from glaces import fondre
from crocs import forge
from corps import miroir, scene_

GRIP = [(2.26,-.48),(2.74,-.48),(2.70,-.74),(2.58,-1.02),(2.50,-1.38),(2.36,-1.50),(2.08,-1.44),(2.04,-1.30),(2.20,-1.0),(2.27,-.74)]
def lacet(a, b, h, w, r=.030, mat='CUIR', serre=1.75, bout=True):
    """Laniere enroulee serre autour d'une piece ovale : a, b = axe ; h, w = demi-hauteur et demi-epaisseur (debut, fin)."""
    a, b = Vector(a), Vector(b); d = (b-a).normalized(); N = Vector((-d.z,0,d.x)); n = int((b-a).length/(r*serre))
    for k in range(n):
        t = k/max(1,n-1); c = a.lerp(b,t); hh = h[0]+(h[1]-h[0])*t+r*.45; ww = w[0]+(w[1]-w[0])*t+r*.45; q = random.uniform(-.012,.012)
        cable([c+N*hh*math.sin(2*pi*j/12)+Vector((0,ww*math.cos(2*pi*j/12),0))+d*(q+r*.7*math.sin(2*pi*j/12)) for j in range(12)], r, M[mat], nom='laniere serree', cyc=True, res=5)
    if bout:
        c = b-N*(h[1]*.4)-Vector((0,w[1]+r*1.6,0))
        for s in (-1,1): cable([c, c+Vector((.02*s,-.03,-.10)), c+Vector((.05*s,-.02,-.22)), c+Vector((.03*s,-.01,-.34))], r*.62, M[mat], [1,1,.9,.5], 'bout de laniere')
def plaquettes(ct, ep, mat, rivets_, soie=.075, lissage=6):
    """Manche de couteau : une soie d'acier prise entre deux plaquettes de bois, gros rivets laiton."""
    q = lisse(ct, lissage); c = Vector((sum(p[0] for p in q)/len(q), sum(p[1] for p in q)/len(q)))
    profil(q, soie, M['VIF'], 'soie', bev=.012)
    for s in (-1,1): profil([(c.x+(x-c.x)*.965, c.y+(z-c.y)*.955) for x, z in q], (ep-soie)/2, mat, 'plaquette', y=s*(ep+soie)/4, bev=min(.075,(ep-soie)*.42), seg=6)
    for x, z in rivets_:
        for s in (-1,1): tour([(-.02,.050),(.010,.050),(.020,.040),(.024,.012)], M['LAITON'], (x,s*ep/2,z), 'Y' , n=28, nom='gros rivet').rotation_euler = (0,0,s*pi/2)
def fond():
    """Piece de fonte qui ferme l'arriere du bati et porte les chiens."""
    profil([(1.84,.16),(1.92,.30),(2.12,.32),(2.12,-.44),(1.90,-.46),(1.82,-.36)], .55, M['NOIR'], 'fond de bati', bev=.03)
def dessous(): profil([(2.10,-.44),(2.92,-.44),(2.82,-.54),(2.18,-.54)], .44, M['NOIR'], 'sous-garde', bev=.02)

def crosse_A():
    """Le manche de couteau : soie d'acier entre deux plaquettes de noyer, sur la crosse comme sur la poignee."""
    fond(); dessous(); b = noyer('noyer use', (.115,.045,.018), coat=.35, usure=1.3)
    plaquettes([(1.98,.17),(1.60,.10),(1.20,-.06),(.80,-.20),(.38,-.26),(.22,-.42),(.20,-.90),(.32,-1.10),(.62,-1.06),(1.00,-.84),(1.34,-.58),(1.68,-.44),(1.98,-.40)], .40, b, ((1.50,-.13),(1.08,-.32),(.62,-.52),(.48,-.86)))
    plaquettes(GRIP, .40, b, ((2.46,-.66),(2.38,-.98),(2.28,-1.30)))
    profil([(1.70,.20),(2.02,.24),(2.02,-.46),(1.74,-.50),(1.66,-.30),(1.64,.02)], .50, M['ACIER'], 'mitre', bev=.035); tour([(0,.07),(.44,.07)], M['VIDE'], (.40,.22,-1.0+.02), 'Y', 24, 'trou'); tore(.075, .014, M['LAITON'], (.40,-.205,-.98), (0,0,pi/2)); tour([(0,.066),(.01,.066)], M['VIDE'], (.40,-.200,-.98), 'Y', 24, 'trou')

def matiere_os():
    def b(g):
        n = g.bruit(4,8,.7,(1.6,3,3)); e = g.op('MINIMUM', g.rampe(cellules(g, 4.5, True, (.35,1.4,1.4)), 0, .022), g.rampe(g.bruit(20,6,.7,(.25,2,2)), .30, .36, .35, 1))
        c = g.mel(g.rampe(n,.34,.64), (.47,.385,.245), (.17,.105,.05)); return g.mel(e, (.055,.032,.016), c), g.rampe(n,.3,.7,.35,.6), cst(g,0), e
    return usee('os', b, nu=(.74,.68,.54), rouille=.25, usure=.8, coat=.15, crasse=1., force=.4, dist=.02)
def crosse_B():
    """L'os : un femur de boeuf sert de crosse, tenu par une douille de fonte et des frettes."""
    fond(); dessous(); o = matiere_os(); L = [(2.0,0,-.10),(1.62,0,-.16),(1.15,0,-.34),(.72,0,-.55),(.46,0,-.70)]
    ob = [cable(L, .175, o, [1.02,.86,.76,.94,1.2], res=12), cable([(.80,0,-.50),(.66,.02,-.36),(.52,.02,-.36)], .085, o, [.9,1.1,.8]), cable([(.66,0,-.62),(.60,-.03,-.86),(.50,-.03,-.96)], .10, o, [.9,.9,.7])]
    for y, x, z, r in ((-.105,.40,-.60,.150),(.115,.38,-.60,.155),(-.120,.38,-.86,.185),(.130,.42,-.88,.165),(0,.50,-.74,.19),(-.06,.34,-.72,.13)): ob.append(sphere(r, (x,y,z), o, (1,.95,1.05)))
    bpy.context.view_layer.update(); fondre(ob, o, .014, 'femur')
    profil([(1.58,.10),(2.02,.22),(2.02,-.44),(1.64,-.42)], .46, M['NOIR'], 'douille', bev=.05); d = Vector((-.47,0,-.20)).normalized()
    for x, z in ((1.42,-.232),(.80,-.512)):
        for k in (-1,0,1):
            t = tore(.158, .019, M['ACIER'], Vector((x,0,z))+d*k*.034); t.rotation_mode = 'QUATERNION'; t.rotation_quaternion = d.to_track_quat('X','Z')
    lacet((1.32,0,-.272), (.92,0,-.452), (.142,.142), (.142,.142), .026)
    for z in (.10,-.32): boulon(1.76, -.23, z, .040, L=.01)
    plaque_grip = profil(lisse(GRIP,6), .30, M['NOIR'], 'ame de poignee', bev=.09, seg=5); lacet((2.47,0,-.62), (2.27,0,-1.36), (.235,.215), (.165,.155), .034, bout=False)
    ob = [sphere(.17, (2.16,s*.085,-1.52), o, (1.15,.85,.8)) for s in (-1,1)]+[sphere(.15, (2.32,0,-1.49), o, (1.1,1.1,.75))]; bpy.context.view_layer.update(); fondre(ob, o, .014, 'pommeau en os')

def crosse_C():
    """Le fer forge : la crosse reprend l'esse, une barre martelee qui finit en crochet autour de l'epaule."""
    fond(); dessous(); F = bpy.data.materials['acier forge']
    forge([(2.02,.02),(1.60,.05),(1.05,.04),(.58,-.02),(.28,-.20),(.18,-.52),(.24,-.86),(.46,-1.06),(.74,-1.02),(.86,-.82),(.76,-.66)], [.18,.18,.18,.19,.22,.24,.22,.18,.13,.08,.012], [.20,.18,.18,.19,.19,.18,.18,.19,.17,.11,.012], F, 'crosse forgee')
    forge([(2.02,-.34),(1.55,-.36),(1.0,-.42),(.52,-.50),(.20,-.54)], [.15,.13,.12,.13,.15], [.17,.14,.13,.14,.16], F, 'contrefiche', vrille=(.25,.68,2))
    lacet((1.62,0,.05), (.82,0,.015), (.115,.115), (.115,.115), .032)
    av = scene_()
    for x, a in ((.185,-.40),(.185,-.66)): boulon(x+.01, -.12, a, .034, L=.008)
    miroir([o for o in scene_() if o not in av]); b = noyer('noyer noir', (.060,.024,.011), coat=.4, usure=1.3); profil(lisse(GRIP,6), .40, b, 'poignee', bev=.13, seg=6)
    forge([(2.12,-.50),(2.10,-.80),(2.02,-1.10),(1.90,-1.36),(1.96,-1.56),(2.20,-1.60),(2.44,-1.52)], [.16,.15,.15,.16,.18,.17,.03], [.09,.08,.08,.10,.12,.10,.03], F, 'dos de poignee')
    av = scene_()
    for x, z in ((2.48,-.64),(2.33,-1.22)): boulon(x, -.198, z, .040, L=.006)
    for k in range(5): z = -.80-k*.075; x = 2.44-k*.022; cable([(x-.15,-.175,z+.02),(x,-.207,z),(x+.15,-.175,z-.03)], .012, M['LAITON'], [.4,1,.4], 'filet laiton')
    miroir([o for o in scene_() if o not in av])

def crosse_D():
    """Le pistolet : plus de crosse, une grosse poignee courbe a pommeau de laiton, chaine de poignet."""
    fond(); dessous(); b = noyer('noyer rouge', (.125,.036,.016), coat=.6, usure=1.2)
    ct = [(2.16,-.46),(2.80,-.46),(2.74,-.72),(2.54,-1.02),(2.26,-1.32),(1.96,-1.54),(1.72,-1.62),(1.56,-1.48),(1.70,-1.30),(1.92,-1.08),(2.10,-.78)]
    profil(lisse(ct,7), .44, b, 'poignee courbe', bev=.15, seg=7); F = bpy.data.materials['acier forge']
    forge([(2.13,-.46),(2.07,-.80),(1.90,-1.08),(1.70,-1.28),(1.60,-1.40)], [.15,.13,.13,.14,.15], [.07]*5, F, 'bande de dos')
    d = Vector((-.62,0,-.62)).normalized(); c = Vector((1.68,0,-1.53)); q = d.to_track_quat('X','Z')
    for pr, m in (([(-.10,.205),(-.06,.235),(.02,.24),(.10,.21),(.16,.14),(.19,.06),(.195,.004)], 'LAITON'), ([(-.13,.20),(-.12,.25),(-.075,.25),(-.065,.20)], 'NOIR'), ([(.17,.075),(.20,.072),(.42,.004)], 'POINTE')):
        o = tour(pr, M[m], c, n=40, nom='pommeau'); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q
    for k in range(8): a = 2*pi*k/8; pointe(c+d*.03+q @ Vector((0,.225*math.cos(a),.225*math.sin(a))), q @ Vector((.35,math.cos(a),math.sin(a))), .10, .035, 'POINTE')
    for t in range(6): u = t/5; x, z = 2.52+(1.98-2.52)*u-.06*math.sin(pi*u)*0, -.62+(-1.36+.62)*u; sphere(.026, (x+.05*math.sin(pi*u),-.222,z), M['LAITON'])
    tore(.085, .022, M['VIF'], (1.76,0,-.10), (pi/2,0,0), 'anneau de poignet'); tour([(-.06,.06),(.10,.06)], M['NOIR'], (1.80,0,-.0), nom='piton'); chaine((1.72,-.02,-.20), (1.60,-.16,-1.28), .10, .017, 1.15)
    profil([(1.70,.10),(1.86,.20),(1.90,-.40),(1.74,-.34)], .46, M['ACIER'], 'plaque arriere', bev=.03)

CROSSES = dict(A=crosse_A, B=crosse_B, C=crosse_C, D=crosse_D)
