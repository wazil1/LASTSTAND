# Recette Roblox du 54B Croc (FINI.md du 26/12/2026). Numeros : morceaux.txt
# Le givre depend de X : l'arme est cuite a sa place d'origine.
ARME = 'armes/54B-croc'; FONCTION = 'p54B+finir'; GRAINE = 606; NOMBRE = 680
REFERENCE = 'armes/54B-croc/rendus/p7-final/hero.png'
CUITS = ('ombre',); CUITS_NUM = set(); GARDER = set(range(547,554))                       # fentes, graduations, texte : dessines dans la texture
DECIMER = {'chair': 1700, 'nuage': 420}
# pieces identiques : une seule place dans l'image. Pas celles que le givre change selon X (brides, canons, forge).
EMPILER = 'cran,griffe,pointe,entretoise,rondelle,ecrou,ondule,dent courbe,gencive,cuir enroule,laniere serree,volant,bras,moyeu,jante,vis,filet laiton,bague,stalactite,levre,bielle,axe,detente,chien,cylindre,culasse'.split(',')
D1 = (2.46,-.30,-.02); T = (4.08,0,-1.11)
PIECES = {
  'Canons': dict(atlas='canons'), 'Tuyaux': dict(atlas='tuyaux'), 'Bati': dict(atlas='bati'),
  'Volant_D': dict(atlas='meca', pivot=D1), 'Volant_G': dict(atlas='meca', pivot=(2.46,.30,-.02)), 'Bielle_D': dict(atlas='meca', pivot=(2.57,-.38,.06)), 'Bielle_G': dict(atlas='meca', pivot=(2.57,.38,.06)),
  'Compresseur': dict(atlas='meca'), 'Manometre': dict(atlas='tuyaux'), 'Aiguille': dict(atlas='tuyaux', pivot=(3.20,-.44,.36)),
  'Chien_D': dict(atlas='meca', pivot=(2.03,-.15,.33)), 'Chien_G': dict(atlas='meca', pivot=(2.03,.15,.33)), 'Detente_D': dict(atlas='meca', pivot=(2.98,-.04,-.46)), 'Detente_G': dict(atlas='meca', pivot=(3.12,.05,-.46)),
  'Esse': dict(atlas='esse'), 'Bouche': dict(atlas='bouche'), 'Crosse': dict(atlas='crosse'), 'Poignee': dict(atlas='poignee'),
  'Tambour': dict(atlas='tambour', pivot=T), 'Mains': dict(atlas='mains', pivot=T), 'Nuage': dict(atlas='nuage', alpha='alpha', pivot=T), 'Vitre': dict(atlas='vitre', alpha=(.94,.55), pivot=T),
  'Glacons_Tambour': dict(atlas='glace', alpha=True, pivot=T), 'Glacons': dict(atlas='glace', alpha=True),
  'Froid_Canons': dict(atlas='froid', uni=((.06,.40,1), .6, 1))}
PIECES['Lueur_Tambour'] = dict(atlas='lueur_tambour', uni=((.05,.17,.34), .65, .48), ouvert=True, pivot=T)      # bleu profond du verre, vu de biais
AJOUTS = {'Lueur_Tambour': lambda bm, bmesh, Matrix: bmesh.ops.create_cone(bm, cap_ends=False, segments=32, radius1=.47, radius2=.47, depth=.35, matrix=Matrix.Translation(T) @ Matrix.Rotation(1.5707963, 4, 'X'), calc_uvs=True)}
RETOUCHES = dict(mains=dict(couleur=.5), nuage=dict(force=2.2)); GROSSIR = {'Nuage': ((1.12, 1.8, 1.12), (4.09, 0, -1.11))}      # sans refraction, la main paraissait trop claire et le nuage trop faible
TAILLES = dict(glace=256, nuage=512, vitre=512, mains=512, tuyaux=512); TAILLE = 1024
ATTACHES = dict(Bouche_Haut=(6.75,0,.26), Bouche_Bas=(6.75,0,-.17), MainDroite=(2.35,0,-.95), MainGauche=(5.73,0,-.60), Tambour=T)
def dans(i, *p): return any(a <= i <= b for a, b in p)
def piece(i):
    """'' : pas repris (bulles, felures et second nuage, minuscules sous la vitre)."""
    if dans(i, (155,218)): return ''
    if i <= 4: return 'Chien_D'
    if i <= 9: return 'Chien_G'
    if dans(i, (44,47), (139,145)): return 'Tuyaux'
    if i == 59: return 'Aiguille'
    if dans(i, (48,60)): return 'Manometre'
    if i in (61, 555) or dans(i, (586,609)): return 'Poignee'
    if i == 62: return 'Detente_D'
    if i == 63: return 'Detente_G'
    if dans(i, (64,87), (654,679)): return 'Glacons'
    if dans(i, (88,138)): return 'Esse'
    if i == 146: return 'Vitre'
    if dans(i, (147,153)): return 'Mains'
    if i == 154: return 'Nuage'
    if dans(i, (219,356)): return 'Tambour'
    if dans(i, (357,365)): return 'Glacons_Tambour'
    if i in (366, 367): return 'Froid_Canons'
    if dans(i, (368,399)): return 'Bouche'
    if dans(i, (433,442)): return 'Volant_D'
    if dans(i, (486,495)): return 'Volant_G'
    if dans(i, (455,459)): return 'Bielle_D'
    if dans(i, (508,512)): return 'Bielle_G'
    if dans(i, (443,454), (496,507)): return 'Compresseur'
    if dans(i, (460,461), (513,514)): return 'Tuyaux'
    if dans(i, (400,554)): return 'Bati'
    if dans(i, (556,585)): return 'Crosse'
    return 'Canons'          # 10-43, 610-653
def classe(i, nom): return 1 if nom.startswith(('chair','nuage')) else 0
SEPARER = ('Aiguille',)      # cuite a part : sinon elle est peinte sur le cadran et on en voit deux quand elle tourne
CAGES = {0: .014, 1: .035}
def avant_cuisson(H):
    """Le nuage s'efface sur les bords selon l'angle de vue : impossible dans une image. On l'efface selon la distance au centre."""
    m = next(o for o in H if o.name.startswith('nuage')).material_slots[0].material; t = m.node_tree
    r = next(n for n in t.nodes if n.type == 'LAYER_WEIGHT'); g = t.nodes.new('ShaderNodeNewGeometry'); v = t.nodes.new('ShaderNodeVectorMath'); v.operation = 'SUBTRACT'; v.inputs[1].default_value = T
    s = t.nodes.new('ShaderNodeVectorMath'); s.operation = 'MULTIPLY'; s.inputs[1].default_value = (2.4,0,2.4); n = t.nodes.new('ShaderNodeVectorMath'); n.operation = 'LENGTH'
    t.links.new(g.outputs['Position'], v.inputs[0]); t.links.new(v.outputs[0], s.inputs[0]); t.links.new(s.outputs[0], n.inputs[0])
    for l in list(r.outputs['Facing'].links): t.links.new(n.outputs['Value'], l.to_socket)      # la rampe d'origine va de 1 (.25) a 0 (.85) : rayon plein .10, efface a .35
_G = 'armes/54B-croc/rendus/p7-final/cote-gauche/'
REFERENCES = {'gauche': dict(image=_G+'gauche.png'), 'joueur': dict(image=_G+'joueur.png', d=(-10,-6.2,4.6), zoom=1.25)}
def decor(arme, vue, c, cam):
    """Meme lampe et meme fond que dans arme.py."""
    if vue == 'joueur': arme.glaces.lampe(c+(cam-c)*.55+arme.Vector((0,-3,3)), 1100, 1.5, (1,.93,.84))
    arme.boite((26,0,0), (.1,90,60), arme.simple('fond loin', (.020,.030,.036), .9), 0)
