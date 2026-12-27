# 54B : modele complet de cette arme (base + matieres + details). Bouche +X, haut +Z, cote visible -Y, environ 7 unites de long.
# blender -b --factory-startup --python arme.py -- dossier largeur echantillons vues     vues : hero,d1,d2,d3
import sys, os, time, traceback; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, 'commun'))
from textures import *
from textures import _ecrit, _face
from armes3d import *
import croc_modele, crocs, glaces, bouches, corps, crosses, finitions
CROC = 'C'                                  # partie 1 choisie par l'utilisateur : l'esse
GLACE = 'E'                                 # partie 2 choisie : la main dans le tambour
BOUCHE = 'A'                                # partie 3 choisie : la machoire
CORPS = 'C'                                 # partie 4 choisie : le groupe froid
CROSSE = 'C'                                # partie 5 choisie : le fer forge
FINI = 'A'                                  # partie 6 choisie : le givre rampant
E = _ecrit

# ---- matieres et details
def p54B():
    f = (4.0,6.8); matieres_pro(CUIR=cuir_grain('cuir sang', (.085,.022,.012)))
    acier, canon_, cu, fo, F = finitions.matieres_fini(FINI)
    croc_modele.construire(acier, canon_, fo, M['VIF'], M['LAITON'], cu, M['BOIS'], M['CUIR'], M['VIDE'], glace('pain de glace', col=(.38,.68,.90), force=.42), M['GLACE'], M['LAME'], M['GRIP'], crocs.SANS[CROC]+('cage','bouche','corps','bande','poignee','crosse')+(() if CORPS in 'AC' else ('mano',)))
    crocs.croc_E(F); glaces.poser(GLACE); bouches.poser(BOUCHE, F)
    M['ACIER'] = acier; corps.CORPS[CORPS](); crosses.CROSSES[CROSSE]()
    for s in (-1,1):
        for z in (.045,): soudure([(4.2,s*.17,z),(5.6,s*.17,z)],.022)
    for x in (4.18,5.62): ligature(x-.05,.21,0,.26,4,.010)
    finitions.decor(FINI)

def finir():
    '''Éclairs affinés, flamme en dégradé du jaune au rouge.'''
    fl = G('flamme'); t = fl.op('ADD', fl.rampe(axe(fl,0), 7.28, 7.95, 0, .85), fl.op('MULTIPLY', fl.bruit(7,6), .15)); c = degrade(fl, t, [(0,(1,.75,.30)),(.25,(1,.42,.04)),(.6,(1,.14,.005)),(1,(.45,.02,.0))])
    fl.l(c, fl.p.inputs['Base Color']); fl.l(c, fl.p.inputs['Emission Color']); fl.p.inputs['Emission Strength'].default_value = 1.1
    for o in bpy.context.scene.objects:
        if o.name.startswith('eclair'): o.data.bevel_depth *= .55
        if o.type == 'MESH' and o.data.materials and o.data.materials[0] and o.data.materials[0].name == 'feu': o.data.materials[0] = fl.m
F, B, H = (.10,-1,.12), (.75,-1,.22), (-.25,-1,.40)          # directions de camera : face, bouche, dessus arriere
DET = [((2.75,-.3,-.02),F,5.6),((6.72,0,-.02),(1.15,-1,.30),5.6),((4.10,-.1,-1.10),(.30,-1,.10),5.6),((6.9,0,-.22),(1,-.16,.10),6.6),((1.50,0,-.66),(-.30,-1,.10),8.3),((5.55,0,-.10),(.40,-1,.16),6.4)]          # gros plans : point vise, direction, distance
if __name__ == '__main__':
    dossier, larg, ech, vues = sys.argv[sys.argv.index('--')+1:][:4]; vues = vues.split(','); larg = int(larg); t = time.time()
    try:
      base = dossier; P = os.environ.get('PARTIE'); lot = os.environ.get('VARIANTES','').split(',') if P else ['']      # plusieurs variantes en un seul passage
      for va in lot:
        if va: globals()[P] = va; dossier = os.path.join(base, va); os.makedirs(dossier, exist_ok=True)
        random.seed(int('54B'[:2])*10+ord('54B'[2])); vide(); p54B(); finir(); cible, cam, foc = cadrer(); V_ = []
        if 'hero' in vues: V_.append((cam, foc, os.path.join(dossier, 'hero.png')))
        for i, (p, d, dist) in enumerate(DET):
            if 'd%d'%(i+1) in vues: V_.append((Vector(p)+Vector(d).normalized()*dist, 72, os.path.join(dossier, 'd%d.png'%(i+1)), p))
        gau = [v for v in vues if v in ('gauche','joueur')]      # l'autre cote : scene retournee en miroir devant le meme eclairage, puis image retournee (a rendre a part)
        if gau:
            S = Matrix.Diagonal((1,-1,1,1)); bpy.context.view_layer.update()
            for o in [o for o in bpy.context.scene.objects if o.parent is None]: o.matrix_world = S @ o.matrix_world
            bpy.context.view_layer.update()
            for v in gau: c, cam, foc = cadrer(**({} if v == 'gauche' else dict(d=(-10,-6.2,4.6)))); V_.append((cam, foc*(1.25 if v == 'joueur' else 1), os.path.join(dossier, v+'.png'), c))
            if 'joueur' in gau: glaces.lampe(c+(cam-c)*.55+Vector((0,-3,3)), 1100, 1.5, (1,.93,.84))
            boite((26,0,0), (.1,90,60), simple('fond loin', (.020,.030,.036), .9), 0)
        studio(cible, V_, int(ech), (larg, larg*9//16)); print('ARME 54B ok %.0f s' % (time.time()-t), 'objets', len(bpy.context.scene.objects), flush=True)
        for v in gau:
            import numpy as np; im = bpy.data.images.load(os.path.join(dossier, v+'.png')); w, h = im.size; a = np.empty(w*h*4, 'f'); im.pixels.foreach_get(a)
            im.pixels.foreach_set(a.reshape(h,w,4)[:,::-1].ravel()); im.update(); im.save()
    except Exception: print('ECHEC', flush=True); traceback.print_exc(); sys.stderr.flush(); sys.exit(1)
