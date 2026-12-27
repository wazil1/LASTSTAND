# 57B : modele complet de cette arme (base + matieres + details). Bouche +X, haut +Z, cote visible -Y, environ 7 unites de long.
# blender -b --factory-startup --python arme.py -- dossier largeur echantillons vues     vues : hero,d1,d2,d3
import sys, os, time, traceback; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'commun'))
from textures import *
from textures import _ecrit, _face
from armes3d import *
import croc_modele
E = _ecrit

# ---- volumes de base
def a57B():
    L = lum('feu',FEU,3); crosse_metal(1.2,.1,.6)
    for y,z,m,t in ((-.05,.56,'SARCELLE','OXYGÈNE'),(-.05,-.06,'BRIQUE','ACÉTYLÈNE')): reservoir(1.05,3.4,.30,z,m,y); texte(t,(2.22,-.355,z),.19,V('CREME'),.006); tour([(3.36,.1),(3.62,.1)],V('LAITON'),(0,y,z),n=6); sphere(.15,(3.72,y,z),V('LAITON'));
    boite((2.6,0,-.46),(2.3,.44,.26),V('ACIER'),.05); [vis(x,-.22,-.46,V('VIF'),V('VIDE'),.05) for x in (1.6,3.6)]; poignee(2.46,-.56); pontet(2.92,-.56); manometre(3.76,-.1,.90,.2); manometre(3.78,-.1,-.42,.2,2.2); [tour([(0,.05),(.25,.05)],V('LAITON'),(3.74,-.05,z),'Z') for z in (.62,-.36)]
    tuyau([(3.85,-.05,.56),(4.2,0,.55),(4.35,0,.35),(4.45,0,.2)],.065,'SARCELLE'); tuyau([(3.85,-.05,-.06),(4.1,0,-.1),(4.25,0,.0),(4.45,0,.08)],.065,'BRIQUE'); carc(4.35,4.95,-.12,.4,.46,'LAITON',plaque=False,ch=.06); tour([(.4,.05),(.72,.05)],V('NOIR'),(4.62,0,0),'Z'); sphere(.1,(4.62,0,.78),V('BRIQUE'))
    tour([(4.92,.17),(5.0,.22),(5.75,.22),(5.85,.16)],V('BOIS'),(0,0,.14)); [tore(.225,.03,V('CUIR'),(5.05+k*.065,0,.14)) for k in range(10)]
    cable([(5.8,0,.14),(6.3,0,.16),(6.7,0,.08),(7.05,0,-.22)],.08,V('CUIVRE')); cable([(5.8,-.1,.05),(6.3,-.1,.06),(6.62,-.1,-.02),(6.95,-.08,-.3)],.03,V('VIF'))
    o=tour([(-.15,.12),(.18,.12),(.4,.075)],V('LAITON'),(7.05,0,-.22),n=6); o.rotation_euler=(0,.75,0); d=Vector((math.cos(.75),0,-math.sin(.75))); q=Vector((7.05,0,-.22))+d*.4; dents_=[pointe(q-d*.25+Vector((.12*math.sin(.75)*math.cos(t),.12*math.sin(t),.12*math.cos(.75)*math.cos(t))),d,.5,.04) for t in (0,1.05,2.1,3.15,4.2,5.25)]
    f_=tour(courbe([(0,.05),(.12,.10),(.4,.06),(.75,.004)]),L,q,n=24); f_.rotation_euler=(0,.75,0); f_=tour(courbe([(0,.035),(.1,.05),(.3,.004)]),lum('bleu',(.2,.5,1),5),q+d*.02,n=24); f_.rotation_euler=(0,.75,0)
    baionnette(5.1,-.34,1.35,.3); boite((5.0,0,-.2),(.14,.2,.3),V('NOIR'),.02); chaine((1.4,-.25,-.36),(2.35,-.2,-1.4),.18); barbele(5.0,5.7,.24,.24,.14,1)

# ---- matieres et details
def p57B():
    matieres_pro(CUIVRE=bleui('lance chauffee', 5.7, 7.3, (.46,.15,.065), nu=(.92,.5,.3)), LAITON=patine('laiton suie', (.46,.27,.08), .15, nu=(.88,.66,.32)), BOIS=noyer('hetre brut', (.22,.105,.042), coat=0), GRIP=noyer('hetre quadrille', (.20,.09,.035), quad=True), NOIR=fonte('fonte', rouille=.7), ACIER=brosse('acier soude', (.15,.15,.15), .36, rouille=.7), BRIQUE=peinture('rouge gaz', (.40,.028,.014), (.36,.32,.25), rouille=.9), SARCELLE=peinture('bleu gaz', (.015,.11,.16), (.38,.34,.26), rouille=.9))
    a57B(); L = lum('feu+', FEU, 3); yf = -.225; rivets((1.75,-.46),(1.75,-.46),1,yf)
    for z,s in ((.56,'O2  150 BAR'),(-.06,'C2H2  15 BAR')): E(s,(3.19,-.353,z-.13),.048,M['PAPIER']); tour([(1.22,.304),(1.31,.304)],M['DANGER'],(0,-.05,z)); molette(3.72,-.17,z,.10,.07,'BRIQUE' if z<0 else 'SARCELLE'); ligature(3.86,.07,-.05,z,4)
    # rustine soudée sur la bouteille d'acétylène
    o = tour([(0,.309),(.34,.309)],M['ACIER'],(2.62,-.05,-.06),nom='rustine'); bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if not (v.co.y < -.20 and abs(v.co.z) < .18)], context='VERTS'); bm.to_mesh(o.data); bm.free()
    a_ = math.asin(.17/.31); arc = [(-.05-.312*math.cos(-a_+2*a_*k/8), -.06+.312*math.sin(-a_+2*a_*k/8)) for k in range(9)]; soudure([(2.62,*q) for q in arc]+[(2.96,*q) for q in arc[::-1]]+[(2.62,*arc[0])],.020)
    for k in range(3): x = 2.0+k*.30; boite((x,yf-.02,-.46),(.05,.05,.15),M['VIF'],.01,nom='clip'); tour([(-.13,.04),(.02,.045),(.16,.018)],M['LAITON'],(x,yf-.055,-.46),n=6 if k%2 else 20,nom='buse de rechange')
    plaque(3.12,-.46,.42,.17,yf,['SOUDEUR N° 57'],t=.045); soudure([(1.47,-.22,-.33),(3.70,-.22,-.33)],.020)
    plaque(4.65,.06,.40,.20,-.236,['GAZ MIXTE'],t=.055); molette(4.65,-.235,.27,.09,.08,'CUIVRE'); [boulon(x,-.232,z,.022,L=.01) for x in (4.43,4.87) for z in (-.04,)]
    for x,z in ((4.06,.555),(4.15,-.09)): ligature(x,.07,-.01,z,4)
    # écran thermique ajouré et allumeur à silex
    t0 = tube(5.92,6.42,.17,.02,M['ACIER'],0,.15,'ecran'); [boite((6.0+k*.10,.17*math.cos(a),.15+.17*math.sin(a)),(.055,.05,.055),M['VIDE'],.012,(a-pi/2,0,0)) for k in range(5) for a in (pi,pi-.75,pi+.75,pi/2)]; ligature(5.90,.17,0,.15,2); ligature(6.38,.17,0,.15,2)
    cable([(6.42,-.16,.10),(6.75,-.17,-.0),(7.05,-.14,-.27),(7.22,-.10,-.42)],.016,M['VIF']); boite((7.24,-.09,-.44),(.10,.06,.05),M['VIF'],.01,(0,.75,0))
    cable([(4.40,-.24,-.02),(4.2,-.34,-.35),(3.7,-.34,-.62),(3.45,-.12,-.68)],.018,M['VIF'],nom='tringle'); cable([(3.6,.0,.86),(3.9,-.05,1.02),(4.3,-.05,.78),(4.5,-.02,.42)],.036,M['TRESSE'])
    attache(1.5,-.62); attache(5.55,-.10); [pointe((5.35+k*.16,0,.37),(-.25,0,1),.20,.045) for k in range(3)]

def finir():
    '''Éclairs affinés, flamme en dégradé du jaune au rouge.'''
    fl = G('flamme'); t = fl.op('ADD', fl.rampe(axe(fl,0), 7.28, 7.95, 0, .85), fl.op('MULTIPLY', fl.bruit(7,6), .15)); c = degrade(fl, t, [(0,(1,.75,.30)),(.25,(1,.42,.04)),(.6,(1,.14,.005)),(1,(.45,.02,.0))])
    fl.l(c, fl.p.inputs['Base Color']); fl.l(c, fl.p.inputs['Emission Color']); fl.p.inputs['Emission Strength'].default_value = 1.1
    for o in bpy.context.scene.objects:
        if o.name.startswith('eclair'): o.data.bevel_depth *= .55
        if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name == 'feu': o.data.materials[0] = fl.m
F, B, H = (.10,-1,.12), (.75,-1,.22), (-.25,-1,.40)          # directions de camera : face, bouche, dessus arriere
DET = [((2.7,-.3,.1),F,6.0),((6.75,0,-.2),(.45,-1,.12),5.0),((4.4,-.1,.2),(.3,-1,.22),4.6)]          # gros plans : point vise, direction, distance
if __name__ == '__main__':
    dossier, larg, ech, vues = sys.argv[sys.argv.index('--')+1:][:4]; vues = vues.split(','); larg = int(larg); t = time.time()
    try:
        for n in [v for v in vues if v[0] == 's']:          # silhouettes du point 1
            sys.path.insert(0, ICI); import silhouettes; random.seed(570); vide(); silhouettes.construire(n[:2]); cible, cam, foc = cadrer({'2':(9,-10,2.2),'3':(-9,-9,5)}.get(n[2:], (5.0,-12.5,2.3))); studio(cible, [(cam, foc, os.path.join(dossier, n+'.png'))], int(ech), (larg, larg*9//16)); print('ARME 57B', n, 'ok %.0f s' % (time.time()-t), flush=True)
        for n in sorted({v[:2] for v in vues if v[0] == 'b'}):          # bouches de la partie 2 : gros plan, et arme entiere avec le suffixe h
            sys.path.insert(0, ICI); import bouches; random.seed(571); vide(); bouches.construire(n); cible, cam, foc = cadrer(); q = Vector((6.75,0,.08)); V_ = []
            if n in vues: V_.append((q+Vector((1,-.95,.24)).normalized()*7.2, 62, os.path.join(dossier, n+'.png'), q))
            if n+'h' in vues: V_.append((cam, foc, os.path.join(dossier, n+'h.png')))
            studio(cible, V_, int(ech), (larg, larg*9//16)); print('ARME 57B', n, 'ok %.0f s' % (time.time()-t), flush=True)
        for n in sorted({v[:2] for v in vues if v[0] in 'rmnopqt'}):          # nouvelle base reacteur : cote, et trois quarts avant avec le suffixe 2
            sys.path.insert(0, ICI); import reacteur, monobloc; random.seed(572); vide(); V_ = []
            try: (monobloc if n[0] in 'mnopqt' else reacteur).construire(n)
            except Exception: print('ECHEC', n, flush=True); traceback.print_exc(); sys.stderr.flush(); continue
            for v in [v for v in vues if v[:2] == n and v[2:] != '4']: cible, cam, foc = cadrer({'2':(9,-10,2.6),'3':(-9,-9,5)}.get(v[2:], (4.2,-12.5,2.0))); V_.append((Vector((3.38,-.80,.30))+Vector((.42,-1,.16)).normalized()*6.2, 74, os.path.join(dossier, v+'.png'), Vector((3.38,-.80,.30)))) if n[0] == 't' and v[2:] == '5' else V_.append((cam, foc*(.87 if n[0] == 'p' else 1), os.path.join(dossier, v+'.png'))) if n[0] not in 'no' or v[2:] else V_.append((Vector((5.75,0,.2))+Vector((1,-.82,.20) if n[0] == 'n' else (1,-.52,.15)).normalized()*7.4, 66, os.path.join(dossier, v+'.png'), Vector((5.75,0,.2))))
            studio(cible, V_, int(ech), (larg, larg*9//16))
            if n+'4' in vues:          # cote gauche, celui que voit le joueur : on fait passer lumieres et fond de l'autre cote
                T_ = Matrix.Translation(cible) @ Matrix.Rotation(math.pi, 4, 'Z') @ Matrix.Translation(-Vector(cible)); sc = bpy.context.scene; ob = [o for o in sc.objects if o.type == 'LIGHT' or (o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name.startswith('fond'))]
                for o in ob: o.hide_viewport = True
                bpy.context.view_layer.update(); v = Vector((-9,8,4.5)).normalized(); cam = Vector(cible)+v*(Vector(V_[-1][0])-Vector(cible)).length; o = sc.camera; o.location = cam; o.rotation_euler = (-v).to_track_quat('-Z','Y').to_euler(); o.data.lens = V_[-1][1]*.92
                for o in ob: o.hide_viewport = False; o.matrix_world = T_ @ o.matrix_world
                sc.render.filepath = os.path.join(dossier, n+'4.png'); bpy.ops.render.render(write_still=True)
            print('ARME 57B', n, 'ok %.0f s' % (time.time()-t), flush=True)
        if vues[0][0] in 'sbrmnopqt': sys.exit(0)
        random.seed(int('57B'[:2])*10+ord('57B'[2])); vide(); p57B(); finir(); cible, cam, foc = cadrer(); V_ = []
        if 'hero' in vues: V_.append((cam, foc, os.path.join(dossier, 'hero.png')))
        for i, (p, d, dist) in enumerate(DET):
            if 'd%d'%(i+1) in vues: V_.append((Vector(p)+Vector(d).normalized()*dist, 72, os.path.join(dossier, 'd%d.png'%(i+1)), p))
        studio(cible, V_, int(ech), (larg, larg*9//16)); print('ARME 57B ok %.0f s' % (time.time()-t), 'objets', len(bpy.context.scene.objects), flush=True)
    except Exception: print('ECHEC', flush=True); traceback.print_exc(); sys.stderr.flush(); sys.exit(1)
