# Recette Roblox du 54C Azote, corps F (FINI.md du 26/12/2026). Numeros : morceaux.txt
ARME = 'armes/54C-azote'; FONCTION = 'harpon'; GRAINE = 542; NOMBRE = 349
_G = 'armes/54C-azote/rendus/v2-final3/'; REFERENCE = _G+'hero.png'
REFERENCES = {'gauche': dict(image=_G+'gauche.png', d=(5.9,-12.2,2.3)), 'joueur': dict(image=_G+'joueur.png', d=(-10,-6.2,4.6))}
def decor(arme, vue, c, cam):
    """Meme lampe et meme fond que dans arme.py."""
    if vue != 'joueur': return
    b = arme.bpy; l = b.data.objects.new('l', b.data.lights.new('l','AREA')); l.data.energy = 1100; l.data.size = 1.5; b.context.scene.collection.objects.link(l); l.location = c+(cam-c)*.55+arme.Vector((0,-3,3)); l.rotation_euler = (c-l.location).to_track_quat('-Z','Y').to_euler(); arme.boite((26,0,0), (.1,90,60), arme.simple('fond loin', (.020,.030,.036), .9), 0)
CUITS = ('ombre',)                         # dessines dans la texture, pas en volume : fentes, graduations, trous
DECIMER = dict(rime=800, Gear=420)
N2 = 'lueur'
# pivot : point d'articulation, en unites Blender ; None = centre de l'arme. Volant, engrenage et pistons : les deux cotes dans la meme piece, ils bougent donc ensemble.
PIECES = {
  'Crosse': dict(atlas='crosse'), 'Bouteilles': dict(atlas='bouteilles'), 'Carter': dict(atlas='carter'),
  'Vilebrequin': dict(atlas='meca', pivot=(2.96,0,.075)), 'Piston_Arriere': dict(atlas='meca', pivot=(2.96,0,.075)), 'Piston_Avant': dict(atlas='meca', pivot=(2.96,0,.075)), 'Aiguille': dict(atlas='meca', pivot=(3.43,-.366,-.13)), 'Aiguille_Gauche': dict(atlas='meca', pivot=(3.43,.366,-.13)),
  'Poignees': dict(atlas='poignees'), 'Detente': dict(atlas='poignees', pivot=(3.17,0,-.42)), 'Canon': dict(atlas='canon'), 'Tete': dict(atlas='tete'),
  'Glace': dict(atlas='glace', alpha=True), 'Azote_Reservoir': dict(atlas=N2), 'Azote_Canon': dict(atlas=N2), 'Verre_Reservoir': dict(atlas='verre', verre=True), 'Verre_Canon': dict(atlas='verre', verre=True)}
TAILLES = dict(glace=1024, lueur=512, meca=512); TAILLE = 1024
ATTACHES = dict(Bouche=(6.80,0,.10), Buse_1=(6.80,-.23,.17), Buse_2=(6.80,.05,-.13), Buse_3=(6.80,.18,.26), Pointe=(7.82,0,.10), MainDroite=(2.45,0,-.90), MainGauche=(4.18,0,-.92))
# copies a gauche (corps F) -> leur modele a droite
JUMEAU = {**{105+k: 51+k for k in range(14)}, 119: 66, 120: 67, 121: 68, **{122+k: 69+k for k in range(36)}, **{158+k: 29+k for k in range(5)}, **{163+k: 35+k for k in range(5)}}
SYM = {215: 214}          # pas les bouteilles : la copie est decalee, la face visible de gauche recevait la face interieure rouillee de droite
EMPILER = 'Gear,cylindre,culasse,piston,bielle,tour,cable,plaque emaillee,boite,Bolt,manometre,rivet,bouteille,col,robinet,ressort'.split(',')
def famille(i): return JUMEAU.get(i, SYM.get(i, i))      # seules deux vraies jumelles partagent l'image : la neige depend de l'orientation
def piece(i):
    if i in JUMEAU: p = piece(JUMEAU[i]); return 'Aiguille_Gauche' if p == 'Aiguille' else p
    if i == 15: return 'Verre_Reservoir'
    if i == 206: return 'Verre_Canon'
    if i == 16: return 'Azote_Reservoir'
    if i in (207, 342) or 286 <= i <= 297 and i % 2: return 'Azote_Canon'
    if 219 <= i <= 282 or 302 <= i <= 314 or 286 <= i <= 297 or i == 341: return 'Glace'
    if i <= 7 or 28 <= i <= 44: return 'Crosse'
    if i <= 45: return 'Bouteilles'
    if i in (54,55): return 'Piston_Arriere'
    if i in (63,64): return 'Piston_Avant'
    if i == 51 or 70 <= i <= 72: return 'Vilebrequin'
    if i == 92: return 'Aiguille'
    if i <= 168: return 'Carter'
    if i == 181: return 'Detente'
    if i <= 203: return 'Poignees'
    if i <= 301: return 'Canon'
    return 'Tete'
def classe(i, nom):
    """0 : proche de l'original ; 1 : forme molle, recherche plus large."""
    return 1 if nom.startswith(('rime','toron')) else 0
CAGES = {0: .014, 1: .035}
JOUEUR = ((-1.5,1.55,1.35), (5.2,.10,-.10), 26)          # camera du joueur : derriere, a gauche et au dessus
def avant_cuisson(H):
    """La bouteille de gauche sortait grise : l'image validee du cote gauche la montre verte, comme celle de droite."""
    from symetrie import symetriser; symetriser([h for i, h in enumerate(H) if piece(i) and PIECES[piece(i)]['atlas'] == 'bouteilles'])
