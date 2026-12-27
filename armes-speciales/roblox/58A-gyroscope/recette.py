# Recette Roblox du 58A Gyroscope, version normale (FINI.md du 26/12/2026). Numeros : morceaux.txt
ARME = 'armes/58A-gyroscope'; FONCTION = 'normale'; GRAINE = 581; NOMBRE = 760
MODULES = ('gyro','coeurs','bouches','liaisons','interieurs','pistolets','habits','details','gauche','corps','crosses')
REFERENCE = 'armes/58A-gyroscope/rendus/final-gauche/hero.png'
CUITS = ('ombre',)                                           # graduations, fentes, gravures, chiffres noirs : dans la texture
CUITS_NUM = set()                                            # marques de comptage sur la jante
DECIMER = {'Spiral': 1500, 'dent': 260, 'maillon': 190, 'plaquette': 700, 'armature': 420, 'barbele': 900, 'garde': 700}
EMPILER = 'entaille,arceau,pied,tour,rondelle,ecrou,ondule,pointe,anneau,tige,tirant,maillon,vis,plaquette,compteur,manometre,ruban'.split(',')
C = (2.75,0,.10); X = (5.9,0,.05)
PIECES = {
  'Jante': dict(atlas='jante'), 'Berceau': dict(atlas='bas'), 'Recul': dict(atlas='bas'), 'Ressort': dict(atlas='bas', pivot=(4.10,0,-1.13)), 'Compteurs': dict(atlas='bas'), 'Cadrans': dict(atlas='bas'),
  'Aiguille_D': dict(atlas='bas', pivot=(1.42,-.33,-.98)), 'Aiguille_G': dict(atlas='bas', pivot=(1.42,.33,-.98)),
  'Anneau_Ext': dict(atlas='gyro', pivot=C), 'Anneau_Int': dict(atlas='gyro', pivot=C), 'Debris': dict(atlas='gyro', pivot=C),
  'Trou_Noir': dict(atlas='noir', uni=((0,0,0), 0, 1), pivot=C), 'Halo': dict(atlas='halo', uni=((.62,.35,1), 6, 1), pivot=C), 'Braises': dict(atlas='braise', uni=((1,.32,.06), 9, 1), pivot=C),
  'Disque': dict(atlas='disque', alpha='alpha', ouvert=True, pivot=C),
  'Tube': dict(atlas='tube'), 'Debris_Tube': dict(atlas='tube', pivot=(4.95,0,.05)), 'Verre': dict(atlas='verre', verre=True), 'Lueur_Tube': dict(atlas='flux', uni=((.55,.32,1), 7, 1)),
  'Courant_Entree': dict(atlas='courant', alpha='alpha', ouvert=True, pivot=(3.31,0,.10)), 'Courant_1': dict(atlas='courant', alpha='alpha', ouvert=True, pivot=(4.96,0,.05)), 'Courant_2': dict(atlas='courant', alpha='alpha', ouvert=True, pivot=(4.96,0,.05)),
  'Courant_3': dict(atlas='courant', alpha='alpha', ouvert=True, pivot=(4.96,0,.05)), 'Courant_4': dict(atlas='courant', alpha='alpha', ouvert=True, pivot=(6.68,0,.05)), 'Courant_5': dict(atlas='courant', alpha='alpha', ouvert=True, pivot=(6.68,0,.05)),
  'Griffes': dict(atlas='griffes'), 'Bague_1': dict(atlas='tube', pivot=(6.55,0,.05)), 'Bague_2': dict(atlas='tube', pivot=(6.92,0,.05)),
  'Bouche_Noire': dict(atlas='noir', uni=((0,0,0), 0, 1), pivot=(7.40,0,.05)), 'Bouche_Halo': dict(atlas='halo', uni=((.45,.16,1), 7, 1), pivot=(7.40,0,.05)), 'Bouche_Disque': dict(atlas='disque', alpha='alpha', ouvert=True, pivot=(7.40,0,.05)),
  'Miettes': dict(atlas='tube', pivot=(7.40,0,.05)), 'Visee': dict(atlas='tube'),
  'Poignee': dict(atlas='poignee'), 'Garde': dict(atlas='poignee'), 'Detente': dict(atlas='poignee', pivot=(3.02,0,-1.34)), 'Chainette': dict(atlas='poignee', pivot=(1.20,-.06,-2.78)),
  'Voyants': dict(atlas='alerte', uni=((1,.012,.004), 2.2, 1)), 'Griffes_Bas': dict(atlas='griffes_bas')}
TAILLES = dict(disque=512, gyro=512); TAILLE = 1024
ATTACHES = dict(Bouche=(7.40,0,.05), MainDroite=(2.0,0,-2.0), Visee=(4.45,0,.92), TrouNoir=C, Compteur_G=(4.16,.375,-1.02), Compteur_D=(4.16,-.375,-1.02))
def dans(i, *p): return any(a <= i <= b for a, b in p)
def avant_cuisson(H):
    """La plaque DANGER de gauche avait une ecaille rouge sur le D : meme usure qu'a droite, comme sur l'image validee."""
    from symetrie import symetriser; symetriser(H[732:736])
def piece(i):
    if i == 86: return 'Trou_Noir'
    if i == 87: return 'Disque'
    if dans(i, (88,89)): return 'Halo'
    if dans(i, (90,105)): return 'Braises'
    if dans(i, (106,153)) or i == 74 or dans(i, (76,85)): return 'Anneau_Ext'
    if dans(i, (154,193)) or i == 75: return 'Anneau_Int'
    if dans(i, (194,207)): return 'Debris'
    if dans(i, (0,73), (208,227), (449,484), (558,649), (696,731)): return 'Jante' if not dans(i, (74,75)) else None
    if i in (243,244): return 'Ressort'
    if dans(i, (241,253), (650,652)): return 'Recul'
    if dans(i, (276,286), (288,289), (670,680), (682,683)): return 'Cadrans'
    if i == 287: return 'Aiguille_D'
    if i == 681: return 'Aiguille_G'
    if dans(i, (537,555), (738,756)) or i in (557,758): return 'Compteurs'
    if i in (556,757): return 'Voyants'
    if dans(i, (228,240), (485,490), (732,737)): return 'Berceau'
    if i == 269: return 'Detente'
    if dans(i, (265,268), (491,525), (661,663)): return 'Garde'
    if dans(i, (254,264), (270,275), (290,290), (653,660), (664,669)): return 'Poignee'
    if dans(i, (526,536)) or i == 759: return 'Chainette'
    if i == 307: return 'Verre'
    if i == 309: return 'Lueur_Tube'
    if i == 310: return 'Courant_Entree'
    if dans(i, (311,313)): return 'Courant_%d' % (i-310)
    if i in (383,384): return 'Courant_%d' % (i-379)
    if dans(i, (314,339)): return 'Debris_Tube'
    if dans(i, (388,390)): return 'Griffes_Bas'
    if dans(i, (385,406), (409,426), (684,695)): return 'Griffes'
    if i in (427,428): return 'Bague_%d' % (i-426)
    if i == 429: return 'Bouche_Noire'
    if i == 430: return 'Bouche_Halo'
    if i == 431: return 'Bouche_Disque'
    if dans(i, (432,443)): return 'Miettes'
    if dans(i, (444,448)): return 'Visee'
    if dans(i, (291,408)): return 'Tube'
    raise ValueError(i)
def classe(i, nom):
    """Chaque nappe de matiere est cuite seule : elles sont l'une dans l'autre."""
    if i in (310,311,312,313,383,384): return {310:1, 311:1, 312:2, 313:3, 383:4, 384:5}[i]
    if i == 431: return 6
    if i == 87: return 7
    if dans(i, (257,264), (653,660)): return 8          # rainures : cuites avec le bois de la poignee
    return 8 if nom.startswith(('Spiral','barbele','ruban','plaquette','armature','dent')) else 0
SEPARER = ('Aiguille_D','Aiguille_G')      # cuites a part : sinon elles sont peintes sur les cadrans et on en voit deux quand elles tournent
CAGES = {0: .014, 1: .055, 2: .045, 3: .03, 4: .035, 5: .025, 6: .015, 7: .04, 8: .022}
_G = 'armes/58A-gyroscope/rendus/final-gauche/'
REFERENCES = {'gauche': dict(image=_G+'gauche.png', centre=C), 'joueur': dict(image=_G+'joueur.png', d=(-10,-6.2,4.6), zoom=1.2, centre=C)}
def decor(arme, vue, c, cam): arme.boite((26,0,0), (.1,90,60), arme.simple('fond loin', (.020,.030,.036), .9), 0)