# LS 54B Croc : le modele, avec les matieres fournies par l'appelant (genere depuis croc.py)
from atelier import *
def construire(ACIER, CANON, NOIR, VIF, LAITON, CUIVRE, BOIS, CUIR, VIDE, GLACE, GIVRE, LAME, GRIP, sans=()):
    # --- carcasse
    if 'corps' not in sans:
        profil([(1.95,-.40),(2.02,.18),(2.2,.40),(2.5,.50),(3.45,.50),(3.62,.44),(3.62,-.44),(3.3,-.50),(2.3,-.50)], .60, ACIER, 'carcasse', bev=.045)
        for s in (-1, 1):
            profil([(2.2,-.30),(2.24,.16),(2.42,.32),(3.36,.32),(3.5,.2),(3.5,-.22),(3.38,-.34),(2.34,-.34)], .05, NOIR, 'platine', y=s*.315, bev=.018)
            for x, z in ((2.34,-.2),(2.4,.2),(3.36,.2),(3.36,-.22)): vis(x, s*.338, z, VIF, VIDE, .048)
            tour([(0,.115),(.05,.115),(.075,.09),(.09,.05)], ACIER, (3.5, s*.3, -.36), 'Y' if s < 0 else 'X', nom='charniere')
        texte('HALLES N°3', (2.84, -.343, .1), .19, simple('lettres',(.72,.48,.17),.45,.6), .006)
        for i in range(5):                                             # encoches de comptage gravées au couteau
            boite((2.62+i*.075, -.342, -.13+random.uniform(-.01,.01)), (.014,.012,.2), VIF, 0, (0, random.uniform(-.12,.12), 0), 'encoche')
        boite((2.77, -.344, -.13), (.42,.012,.014), VIF, 0, (0,-.38,0), 'encoche')
    for s in (-1, 1):                                              # deux chiens apparents
        profil([(2.12,.36),(2.0,.62),(1.80,.80),(1.70,.80),(1.72,.71),(1.86,.60),(1.93,.40),(2.0,.30)], .12, VIF, 'chien', y=s*.15, bev=.02)
        for k in range(4): boite((1.74+k*.024, s*.15, .795-k*.008), (.010,.125,.03), VIDE, 0, (0,.2,0), 'strie')
    if 'bande' not in sans:
        profil([(2.35,.50),(2.42,.60),(3.5,.60),(3.6,.50)], .2, NOIR, 'bande', bev=.02)
        for k in range(12): boite((2.5+k*.085, 0, .60), (.03,.205,.03), VIDE, 0, nom='strie')

    # --- canons superposés, bande ventilée, brides
    for z in (.26, -.17):
        tube(3.55, 6.5, .205, .055, CANON, z=z, nom='canon'); tour([(3.6,.14),(4.4,.14)], VIDE, (0,0,z))
        tour([(3.55,.25),(3.85,.25),(3.95,.215),(3.96,.2)], ACIER, (0,0,z), nom='tonnerre')
    boite((5.0,0,.53), (2.8,.13,.035), ACIER, .01, nom='bande ventilee')
    for k in range(12): boite((3.75+k*.23,0,.485), (.07,.09,.08), ACIER, .01, nom='pontet bande')
    tour([(0,.04),(.05,.05),(.1,.04),(.12,.015)], LAITON, (6.28,0,.54), 'Z', nom='guidon')
    def bride(x, l=.16):
        profil(lisse([(-.0,.50),(.20,.44),(.26,.26),(.245,.05),(.26,-.17),(.2,-.36),(0,-.42),(-.2,-.36),(-.26,-.17),(-.245,.05),(-.26,.26),(-.20,.44)], 5), l, NOIR, 'bride', bev=.018).matrix_world = Matrix.Translation((x,0,0)) @ Matrix.Rotation(math.pi/2, 4, 'Z')
        for s in (-1,1):
            boite((x, s*.29, .045), (l*.9,.1,.13), ACIER, .02, nom='patte'); vis(x, s*.335, .045, VIF, VIDE, .045)
    bride(4.05); bride(5.72)
    # bouche dentée
    if 'bouche' not in sans:
        tour([(6.36,.25),(6.40,.29),(6.62,.29),(6.66,.26),(6.66,.155),(6.36,.155)], NOIR, (0,0,.26), ferme=True, nom='bouche')
        tour([(6.36,.25),(6.40,.29),(6.62,.29),(6.66,.26),(6.66,.155),(6.36,.155)], NOIR, (0,0,-.17), ferme=True, nom='bouche')
        for z in (() if 'dents' in sans else (.26, -.17)):
            for k in range(10):
                a = 2*math.pi*k/10+.3; y, zz = .225*math.cos(a), .225*math.sin(a)
                if abs(z+zz-.045) < .1 and abs(y) < .16: continue
                tour([(6.63,.05),(6.70,.044),(6.92,.004)], LAME, (0,y,z+zz), n=4, nom='dent')
        for k in range(4):
            for z in (.26,-.17): boite((6.51,-.285 ,z+(-.12+k*.08)), (.14,.03,.026), VIDE, 0, nom='event')

    # --- garde-main bois ficelé de cuir
    if 'garde-main' not in sans:
        profil(lisse([(4.32,-.28),(4.45,-.16),(5.3,-.16),(5.44,-.28),(5.40,-.50),(5.2,-.56),(4.5,-.56),(4.34,-.48)], 5), .56, BOIS, 'garde-main', bev=.13, seg=6)
        for k in range(9):
            x = 4.62+k*.066; i = random.uniform(-.02,.02)
            cable([(x+i,-.29,-.17),(x+.02,-.305,-.36),(x+.03,-.2,-.565),(x+.02,0,-.59),(x+.01,.2,-.565),(x,.305,-.36),(x-i,.29,-.17)], .036, CUIR, nom='laniere')
        cable([(5.17,-.31,-.3),(5.24,-.36,-.44),(5.22,-.38,-.66),(5.28,-.36,-.86)], .024, CUIR, [1,1,.9,.6], 'bout de laniere')
        cable([(5.17,-.31,-.3),(5.33,-.35,-.42),(5.36,-.35,-.6)], .022, CUIR, [1,1,.6], 'bout de laniere')

    # --- circuit de froid
    for dz, r in ((.09,.036),(-.0,.036)):
        cable([(3.3,-.36,.36-dz),(3.52,-.42,.12-dz*.7),(3.9,-.40,.07-dz),(4.6,-.33,.08-dz),(5.3,-.33,.08-dz),(5.62,-.38,.06-dz),(6.0,-.33,.07-dz),(6.42,-.27,.05-dz*.4)], r, CUIVRE, nom='tube froid')
    for x in (4.55, 5.35): boite((x,-.34,.035), (.09,.1,.24), LAITON, .02, nom='collier')
    if 'mano' not in sans:
        tour([(0,.18),(.10,.18),(.13,.165),(.13,.145),(.10,.14)], LAITON, (3.2,-.33,.36), 'Y', nom='manometre')
        tour([(0,.142),(.105,.142)], simple('cadran', (.75,.7,.55), .5), (3.2,-.33,.36), 'Y')
        for k in range(9):
            a = math.radians(-40+k*32.5); boite((3.2-.105*math.cos(a), -.437, .36+.105*math.sin(a)), (.034,.004,.009), VIDE, 0, (0,a,0))
        boite((3.165,-.441,.385), (.13,.006,.014), simple('aiguille',(.5,.02,.01),.4), 0, (0,.65,0)); tour([(0,.018),(.02,.014)], NOIR, (3.2,-.436,.36), 'Y')

    # --- pain de glace en cage
    if 'cage' not in sans:
        g = boite((3.92,0,-.93), (.62,.42,.80), GLACE, .05, nom='glace')
        g.modifiers.new('s','SUBSURF').levels = 0
        s = g.modifiers.new('r','REMESH'); s.mode='VOXEL'; s.voxel_size=.018; s.use_smooth_shade=True
        tx = bpy.data.textures.new('t','CLOUDS'); tx.noise_scale=.22; d=g.modifiers.new('d','DISPLACE'); d.texture=tx; d.strength=.10; d.mid_level=.55
        boite((3.92,0,-.52), (.80,.56,.13), NOIR, .025, nom='col'); boite((3.92,0,-1.37), (.74,.52,.09), NOIR, .025, nom='semelle')
        for sx in (-1,1):
            for sy in (-1,1): boite((3.92+sx*.34, sy*.235, -.94), (.055,.055,.84), ACIER, .012, nom='montant')
        for z in (-.80,-1.10):
            for sy in (-1,1): boite((3.92, sy*.25, z), (.72,.03,.05), ACIER, .01, (0, .0, 0), 'barreau')
        for sx in (-1,1): vis(3.92+sx*.34, -.262, -1.37, VIF, VIDE, .035); vis(3.92+sx*.3, -.28, -.52, VIF, VIDE, .04)

    # --- croc de boucher
    if 'croc' not in sans:
        P0 = [(5.88,0,-.42),(5.88,0,-.75),(5.92,0,-1.12),(6.14,0,-1.42),(6.50,0,-1.42),(6.74,0,-1.18),(6.76,0,-.90),(6.64,0,-.62)]
        cable(P0, .085, LAME, [1,1,1.02,1.05,1,.85,.55,.03], 'croc', res=32)
        tour([(-.62,.085),(-.6,.13),(-.5,.14),(-.40,.14)], NOIR, (5.88,0,0), 'Z', nom='embase'); boite((5.88,0,-.41), (.34,.34,.12), NOIR, .03, nom='semelle croc')
        for s in (-1,1): vis(5.80, s*.165, -.41, VIF, VIDE, .035); vis(5.96, s*.165, -.41, VIF, VIDE, .035)
        # chaîne entre la cage et le croc
        a, b = Vector((4.32,-.20,-1.33)), Vector((5.86,-.10,-.86)); n = 19
        for k in range(n):
            t = k/(n-1); p = a.lerp(b, t); p.z -= .42*4*t*(1-t)*.62
            t2 = min(1, t+.02); q = a.lerp(b, t2); q.z -= .42*4*t2*(1-t2)*.62
            di = (q-p).normalized() if k < n-1 else Vector((.8,0,.6))
            o = cable([(-.068,0,0),(-.035,.036,0),(.035,.036,0),(.068,0,0),(.035,-.036,0),(-.035,-.036,0)], .0145, VIF if k%4 else NOIR, nom='maillon', cyc=True, res=6)
            o.matrix_world = Matrix.Translation(p) @ di.to_track_quat('X','Z').to_matrix().to_4x4() @ Matrix.Rotation(math.pi/2*(k%2)+.35, 4, 'X')
        boite((4.31,-.22,-1.33), (.07,.06,.09), NOIR, .015)

    # --- poignée, pontet, détente
    if 'poignee' not in sans:
        profil(lisse([(2.26,-.50),(2.74,-.50),(2.70,-.74),(2.58,-1.02),(2.50,-1.38),(2.36,-1.50),(2.08,-1.44),(2.04,-1.30),(2.20,-1.0),(2.27,-.74)], 6), .40, GRIP, 'poignee', bev=.12, seg=6)
        for k in range(0):
            z = -.78-k*.075; cx = 2.47-k*.030
            cable([(cx-.20,-.13,z+.03),(cx-.1,-.207,z+.01),(cx+.1,-.207,z-.03),(cx+.19,-.13,z-.05)], .022, CUIR, nom='grip')
        vis(2.47,-.195,-.63,LAITON,VIDE,.05); boite((2.235,0,-1.47), (.42,.36,.05), VIF, .02, (0,.2,0), 'talon')
    cable([(2.72,0,-.50),(2.80,0,-.74),(3.0,0,-.86),(3.24,0,-.82),(3.36,0,-.66),(3.38,0,-.48)], .04, NOIR, nom='pontet')
    cable([(2.98,-.04,-.46),(3.03,-.04,-.58),(3.0,-.04,-.72)], .034, VIF, [1.1,1,.6], 'detente'); cable([(3.12,.05,-.46),(3.17,.05,-.58),(3.14,.05,-.71)], .034, VIF, [1.1,1,.6], 'detente')

    # --- crosse sciée, renforts cloutés
    if 'crosse' not in sans:
        profil(lisse([(2.10,.34),(2.10,-.36),(1.72,-.42),(1.30,-.66),(.78,-1.00),(.52,-1.04),(.40,-.84),(.38,-.52),(.52,-.34),(1.0,-.10),(1.55,.22)], 6), .46, BOIS, 'crosse', bev=.13, seg=6)
        profil([(.56,-.27),(.36,-.44),(.34,-.90),(.46,-1.10),(.62,-1.09),(.54,-.9),(.52,-.5),(.66,-.30)], .50, NOIR, 'plaque de couche', bev=.03)
        for z in (-.48,-.68,-.88): vis(.44,-.255,z,VIF,VIDE,.035)
        profil([(1.62,.27),(1.98,.42),(2.06,.40),(2.06,-.42),(1.70,-.47),(1.60,-.30)], .52, ACIER, 'ferrure', bev=.03)
        for x,z in ((1.75,.16),(1.92,.24),(1.76,-.30),(1.94,-.30)): tour([(0,.045),(.02,.042),(.04,.02)], LAITON, (x,-.26,z), 'Y', n=20, nom='clou')
        for k in range(5):
            x = 1.12+k*.075; h = -.06+k*.045; b0 = -.80+k*.045
            cable([(x-.05,-.20,h),(x,-.265,(h+b0)/2),(x+.06,-.18,b0),(x+.06,.18,b0),(x,.265,(h+b0)/2),(x-.05,.2,h),(x-.05,0,h+.05)], .042, CUIR, nom='bandage', cyc=True)

    # --- givre : stalactites
    for k in range(30):
        x = 5.45+random.random()**.7*1.12;
        if 5.72 < x < 6.05: continue
        L_ = random.uniform(.10,.38)*(x-4.9)/1.6; y = random.uniform(-.11,.11)
        base = -.45 if x > 6.36 else -.36
        tour([(0,.032),(L_*.3,.022),(L_*.7,.010),(L_,.001)], GIVRE, (x,y,base), 'Z', n=12, nom='stalactite').rotation_euler = (0, math.pi/2, 0)
    for k in range(0 if 'cage' in sans else 16):
        x = 3.62+k*.04; L_ = random.uniform(.06,.2)
        tour([(0,.022),(L_*.5,.011),(L_,.001)], GIVRE, (x,-.2,-1.40), 'Z', n=10).rotation_euler = (0, math.pi/2, 0)
