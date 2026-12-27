# Recette Roblox du 52A Patin (FINI.md du 26/12/2026). Numeros : morceaux.txt
ARME = 'armes/52A-patin'; FONCTION = 'p52A'; GRAINE = 585; NOMBRE = 708
REFERENCE = 'armes/52A-patin/rendus/v2-deux-cotes/hero.png'
_G = 'armes/52A-patin/rendus/v2-cote-gauche/'; REFERENCES = {'gauche': dict(image=_G+'gauche.png'), 'joueur': dict(image=_G+'joueur.png', d=(-10,-6.2,4.6), zoom=1.25)}
def decor(arme, vue, c, cam):
    if vue == 'joueur': arme.lueur(c+(cam-c)*.55+arme.Vector((0,-3,3)), 1100, 1.5, (1,.93,.84))
CUITS = (); CUITS_NUM = {85, 87, *range(578, 586), 687, 689}          # fentes de vis et graduations : dessinees dans la texture
DECIMER = {}
GROSSIR = {'Vapeur': ((1.18, 1.2, 1.2), (4.53, 0, -.90))}      # le verre de Blender la grossissait
EMPILER = 'anneau,joue,borne,tirant,tete de vis,perle,bras,collier du bras,boule,sphere,tete de bobine,lame,ailette,rondelle,ecrou,ondule,rivet,strie,cercle,barreau,porte-balai,tresse,anode,arceau,palier,archet,vis,bras de verre,vapeur,montant,rayon,virole,bride,machoire,socle,relais,oeil,jumelle,etrier,demi-rail,semelle cuivre,pole,charbon,cosse,raccord'.split(',')      # pieces identiques : une seule place dans l'image
PIECES = {
  'Rail': dict(atlas='rail'), 'Dessus': dict(atlas='dessus'), 'Couteau': dict(atlas='dessus', pivot=(2.62,0,.79)),
  'Crosse': dict(atlas='crosse'), 'Poignee': dict(atlas='poignee'), 'Detente': dict(atlas='poignee', pivot=(2.75,0,-.45)),
  'Moteur': dict(atlas='moteur'), 'Induit': dict(atlas='induit', pivot=(3.60,0,-.90)),
  'Longeron': dict(atlas='patin'), 'Pompe': dict(atlas='patin', pivot=(6.02,0,-1.22)), 'Ressort_Pompe': dict(atlas='patin', pivot=(6.93,0,-1.22)),
  'Bobines': dict(atlas='bobines'), 'Couronne': dict(atlas='couronne'),
  'Mercure': dict(atlas='lueur'), 'Plasma': dict(atlas='lueur'),
  'Vapeur': dict(atlas='vapeur', uni=((.07,.24,1), 1.5, .45)), 'Verre': dict(atlas='verre', verre=True)}
TAILLES = dict(lueur=256, induit=512); TAILLE = 1024
ATTACHES = dict(Bouche=(9.10,0,.19), MainDroite=(2.10,0,-1.0), MainGauche=(6.0,0,-1.22), Hausse=(3.60,0,.75), Guidon=(5.60,0,.75))
VERRE = {328, 331, 334, 337, 340, 343, 346}; MERCURE = {330, 332, 335, 338, 341, 344, 347}
def dans(i, *p): return any(a <= i <= b for a, b in p)
# pieces du cote gauche, ajoutees par cote_gauche() : chacune a sa jumelle a droite
JUMEAU = {}
for _a, _b, _c in ((590,593,191), (594,611,295), (624,625,471), (626,627,482), (628,629,493), (630,635,570), (636,639,3), (640,643,9), (644,647,15), (648,650,382), (651,653,370), (654,662,373), (663,665,387), (666,668,391), (681,685,106), (686,689,84), (690,692,58), (693,695,62), (696,701,44), (702,707,51)): JUMEAU.update({k: _c+k-_a for k in range(_a, _b+1)})
def piece(i):
    """None : arc electrique, a refaire en effet."""
    if dans(i, (23,34), (313,324), (364,367), (445,456), (554,569)): return None
    if i >= 590: return piece(JUMEAU[i]) if i in JUMEAU else None
    if i in VERRE: return 'Verre'
    if i in MERCURE: return 'Mercure'
    if i == 329: return 'Vapeur'
    if i == 461: return 'Plasma'
    if i in (0, 35): return 'Rail'
    if i in (118, 119): return 'Couteau'
    if dans(i, (1,22), (111,162), (570,589)): return 'Dessus'
    if i <= 87: return 'Crosse'
    if i == 105: return 'Detente'
    if i <= 110: return 'Poignee'
    if i == 163 or dans(i, (195,283)): return 'Induit'
    if i <= 363 or dans(i, (382,384)): return 'Moteur'
    if i == 399: return 'Ressort_Pompe'
    if i <= 395: return 'Longeron'
    if i <= 444: return 'Pompe'
    if i <= 513: return 'Bobines'
    return 'Couronne'
def classe(i, nom): return 0
CAGES = {0: .014}
JOUEUR = ((-1.5,1.35,1.75), (6.0,.10,-.10), 26)