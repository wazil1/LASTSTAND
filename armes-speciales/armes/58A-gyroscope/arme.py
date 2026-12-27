# 58A Gyroscope : modele complet. Bouche +X, haut +Z, cote visible -Y, environ 7 unites de long.
# blender -b --factory-startup --python arme.py -- dossier largeur echantillons vues     vues : hero,d1..d4 (arme normale), gauche,joueur,g1,g4 (cote gauche) ; prefixe a = arme amelioree (ahero, ajoueur...) ou planches de choix p2A,p2B...
# Pieces dans gyro.py, noyaux dans coeurs.py, griffes dans bouches.py, liaison dans liaisons.py, coeurs des barres dans interieurs.py, poignee dans pistolets.py, matieres dans habits.py, petits details dans details.py, essais de crosses dans crosses.py. Ancienne version : arme-v1.py.
# Valide par l'utilisateur : partie 1 = silhouette D, "la roue" ; partie 2 = noyau B, "le trou noir" ; partie 3 = griffes D, "la vrille" ; liaison = B, "la coulee" ; interieur = B, "le tube" ; poignee = A, "le pistolet laser" (arme a UNE main) ; habillage normal = A, "l'atelier", version amelioree = C, "les fissures" ; petits details = marques + trophees + compteur.
import sys, os, time, traceback; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI); sys.path.insert(0, os.path.join(ICI, 'commun'))
from gyro import *
from gyro import _face, _ecrit
import coeurs, bouches, corps, liaisons, interieurs, pistolets, habits as tenues, details, gauche

C0 = Vector((2.75,0,.10))          # centre de la roue

def roue(coeur=None, bouche=None, corps_=None, liaison=None, dedans=None, arriere=None, habits=None, details_=None):
    """La roue : le gyroscope est le corps, la main juste dessous, les rails partent de lui. coeur(c) pose noyau et anneaux, bouche() les rails et les griffes."""
    mats(); arriere = arriere or pistolets.tambour_poignee; (habits or tenues.atelier)(); details.teintes(); L = lum('g', GRA, 2.2); c = tuple(C0)
    jante(1.22, .20, .20, 'SARCELLE', c, Matrix.Rotation(-R90,4,'Z'), gorge=.03)
    (coeur or coeurs.trou_noir)(c)
    for k in range(20): t = 2*pi*(k+.5)/20; _face(tour([(0,.028),(.03,.028),(.04,.02)], M['VIF'], (2.75+1.22*math.cos(t),-.20,.10+1.22*math.sin(t)), n=6), -1)
    if not arriere: profil([(2.0,-1.02),(2.6,-1.10),(3.45,-.92),(3.66,-1.05),(3.60,-1.32),(2.15,-1.32),(1.95,-1.12)], .36, M['NOIR'], 'selle', bev=.03); poignee(2.42, -1.28); pontet(2.88, -1.28)
    if bouche or corps_:          # anciennes planches des parties 3 et 4, avant la liaison
        crosse_bois(1.40, .10, None); tour([(1.36,.34),(1.42,.38),(1.62,.36),(1.68,.28)], M['NOIR'], (0,0,.08)); (bouche or bouches.vrille)(); (corps_ or corps.dynamo)()
        return profil(lisse([(4.45,-.36),(5.5,-.36),(5.55,-.60),(5.3,-.78),(4.7,-.78),(4.42,-.60)],5), .34, M['BOIS'], 'garde-main', bev=.10, seg=6)
    liaison() if liaison else liaisons.coulee(dedans or interieurs.tube, arriere)          # crosse, barres et griffes d'un seul tenant ; dedans() = ce qui vit entre les barres
    if details_: details_()

def petits_details(): details.marques(); details.trophees(); details.compteur(); gauche.completer()
def normale(): roue(details_=petits_details)
def amelioree(): roue(habits=tenues.fissures, details_=petits_details)

F, B = (.10,-1,.12), (.75,-1,.22)          # directions de camera
DET = [((2.75,-.1,.1),(.40,-1,.18),7.6),((5.30,0,.02),(.28,-1,.16),7.3),((6.62,0,-.10),B,8.0),((2.75,0,-1.15),(-.10,-1,.08),15.0),((3.15,0,-.62),(.16,-1,.12),13.6),((3.00,0,-.96),(.10,-1,.12),16.0)]          # gros plans : point vise, direction, distance
FIN = [((2.60,0,.02),(.06,-1,.06),9.8),DET[1],DET[2],((2.80,0,-2.22),(.02,-1,.08),11.4)]          # gros plans de l'arme finale : roue, tube, griffes, poignee
if __name__ == '__main__':
    dossier, larg, ech, vues = sys.argv[sys.argv.index('--')+1:][:4]; vues = vues.split(','); larg = int(larg); t = time.time(); res = (larg, larg*9//16)
    gros = lambda i, n: (Vector(DET[i][0])+Vector(DET[i][1]).normalized()*DET[i][2], 72, os.path.join(dossier, n+'.png'), DET[i][0])
    try:
        if vues[0][0] == 'p':          # planches de choix : p2A = module choix_p2, variante A ; p2A.png = arme entiere, p2Ag.png = gros plan GP
            import importlib
            for v in vues:
                random.seed(581); vide(); m = importlib.import_module('choix_'+v[:2]); getattr(m, v[2:])(); cible, cam, foc = cadrer(); V_ = [(cam, foc, os.path.join(dossier, v+'.png'))]
                if hasattr(m, 'GP'):
                    if isinstance(m.GP, dict): DET.append(m.GP[v[2:]])          # cadrage propre a la variante
                    V_.append(gros(len(DET)-1 if isinstance(m.GP, dict) else m.GP, v+'g'))
                studio(cible, V_, int(ech), res); print('ARME', v, 'ok %.0f s' % (time.time()-t), flush=True)
        else:
            DET[:] = FIN
            for pre, faire in (('',normale),('a',amelioree)):
                droite = [n for n in ('hero','d1','d2','d3','d4') if pre+n in vues]; autre = [n for n in ('gauche','joueur','g1','g4') if pre+n in vues]; ou = lambda n: os.path.join(dossier, pre+n+'.png')
                if droite:
                    random.seed(581); vide(); faire(); cible, cam, foc = cadrer(); studio(cible, [(cam, foc, ou('hero')) if n == 'hero' else gros(int(n[1])-1, pre+n) for n in droite], int(ech), res)
                if autre:          # scene en miroir : ne jamais exporter le modele depuis ces vues
                    random.seed(581); vide(); faire(); gauche.retourner(); V_ = []
                    for n in autre:
                        if n[0] == 'g' and n[1:].isdigit(): V_.append(gros(int(n[1])-1, pre+n)); continue
                        c, cam, foc = cadrer(**({} if n == 'gauche' else dict(d=(-10,-6.2,4.6)))); V_.append((cam, foc*(1.2 if n == 'joueur' else 1), ou(n), c))
                    if 'joueur' in autre: boite((26,0,0), (.1,90,60), simple('fond loin', (.020,.030,.036), .9), 0)          # decor seulement
                    studio(tuple(C0), V_, int(ech), res); [gauche.image_a_l_endroit(ou(n)) for n in autre]
                if droite or autre: print('ARME 58A', pre or 'normale', 'ok %.0f s' % (time.time()-t), 'objets', len(bpy.context.scene.objects), flush=True)
    except Exception: print('ECHEC', flush=True); traceback.print_exc(); sys.stderr.flush(); sys.exit(1)
