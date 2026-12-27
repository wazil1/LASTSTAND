# 57B Chalumeau, version amelioree qB (la trempe) : memes formes et memes UV que la base, seules la coque et les volets changent d'image.
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '57B-chalumeau', 'recette.py'), encoding='utf8').read())
FONCTION = 'monobloc.construire:qB'; REFERENCE = _G+'qB5.png'
REFERENCES = {'gauche': dict(REFERENCES['gauche'], image=_G+'qB4.png')}
def famille(i):      # la teinte change autour de la bouche : un volet modele par secteur de trois. Lu par alleger.py : le relancer apres un changement ici
    if 97 <= i <= 141 and (i-97)%3 == 0: return 10+((i-97)//3+1)%15//3
    return 2 if i == 49 else int(i in (6, 52))
