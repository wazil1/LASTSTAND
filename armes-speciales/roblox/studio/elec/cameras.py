# Cameras des images validees, converties dans le repere de Vitrine.luau (arme en (0,100,0)).
# Refait cadrer() de commun/pieces.py sur les boites des pieces du manifeste (sans les eclairs) ; la vue de droite vient de camera.json.
#   python cameras.py <dossier roblox>
import json, os, sys
import numpy as np
R = sys.argv[1]
ARMES = {'52C-catenaire': ((-9, -8.6, 4.4), 1.15, ('Bouche', (6.6, 0, 0))), '52A-patin': ((-10, -6.2, 4.6), 1.25, ('Bouche', (9.10, 0, .19)))}

def cadrer(pts, d, marge=.90):
    lo, hi = pts.min(0), pts.max(0); c = (lo+hi)/2; d = np.array(d, float); d = d/np.linalg.norm(d)*16
    w = -d/np.linalg.norm(d); u = np.cross(w, (0, 0, 1)); u /= np.linalg.norm(u); v = np.cross(u, w)
    for _ in range(5):
        q = pts-(c+d); X = q@u/(q@w); Y = q@v/(q@w); c = c+u*(X.max()+X.min())/2*16+v*(Y.max()+Y.min())/2*16
    k = max((X.max()-X.min())/2/marge, (Y.max()-Y.min())/2*16/9/.72); return c, c+d, 18/k

for arme, (dj, zoom, (nom, p)) in ARMES.items():
    m = json.load(open(os.path.join(R, 'import', arme, 'manifeste.json'), encoding='utf8')); a = m['attaches'][nom]
    ctr = np.array((p[0]+a[2], p[1]+a[0], p[2]-a[1]))                                   # centre de l'arme dans Blender
    P = []
    for q in m['pieces'].values():
        c, t = np.array(q['centre']), np.array(q['taille'])/2
        P += [c+t*(i, j, k) for i in (-1, 1) for j in (-1, 1) for k in (-1, 1)]
    P = np.array(P); B = np.stack((-P[:, 2], -P[:, 0], P[:, 1]), 1)+ctr                  # Roblox vers Blender
    M = B*(1, -1, 1)                                                                    # scene en miroir des vues gauche et joueur
    rb = lambda q: '%.3f, %.3f, %.3f' % (-(q[1]-ctr[1]), q[2]-ctr[2]+100, -(q[0]-ctr[0]))
    j = json.load(open(os.path.join(R, arme, 'camera.json'))); hc, hk, hf = cadrer(B, (5.0, -12.5, 2.3))
    print('==', arme, 'centre', ctr.round(4), '| controle droite : ecart cible', (hc-np.array(j['cible'])).round(3), 'focale', round(hf, 1), 'vraie', round(j['focale'], 1))
    print('droite  cam', rb(j['cam']), ' cible', rb(j['cible']), ' focale %.2f' % j['focale'])
    mir = lambda q: np.array(q)*(1, -1, 1)
    print('gauche  cam', rb(mir(j['cam'])), ' cible', rb(mir(j['cible'])), ' focale %.2f' % j['focale'])
    c, k, f = cadrer(M, dj); print('joueur  cam', rb(mir(k)), ' cible', rb(mir(c)), ' focale %.2f' % (f*zoom))
