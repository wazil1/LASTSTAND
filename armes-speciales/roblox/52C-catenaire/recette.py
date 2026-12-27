# Recette Roblox de la 52C Catenaire (FINI.md du 26/12/2026). Numeros : morceaux.txt
ARME = 'armes/52C-catenaire'; FONCTION = 'arme'; GRAINE = 587; NOMBRE = 675
REFERENCE = 'armes/52C-catenaire/rendus/final-complet/hero.png'
CUITS = ('ombre',)
CUITS_NUM = set(); MIROIR = {313}
DECIMER = {'ressort': 700, 'crosse evidee': 3200, 'griffe': 420, 'coup de fouet': 420, 'sangle': 420, 'pontet': 300}
EMPILER = 'crosse evidee,ondule,rondelle,ecrou,bras,rivet,isolateur,anneau,poignee,culot,cartouche,tete,ressort,griffe,tige,sphere,couronne,collecteur,moyeu,fond lumineux,vis,cable,tour,chape,barre,jonc,ailette,nervure,coup de fouet,bride,barrette'.split(',')
G, P = (3.165,.20), (3.765,-.285)
A = {'D': -1, 'G': 1}
PIECES = {'Corps': dict(atlas='corps'), 'Tole_D': dict(atlas='tole'), 'Tole_G': dict(atlas='tole'), 'Cabine': dict(atlas='tole'), 'Crosse': dict(atlas='crosse'), 'Avant': dict(atlas='avant'), 'Canon': dict(atlas='canon'),
  'Detente': dict(atlas='corps', pivot=(2.75,0,-.64)), 'Electrode': dict(atlas='bouche'), 'Bras_Haut': dict(atlas='bouche', pivot=(5.06,0,.48)), 'Bras_Bas': dict(atlas='bouche', pivot=(5.06,0,-.48)), 'Vitres': dict(atlas='vitre', uni=((.52,.72,.82), .50, 1)), 'Voyants': dict(atlas='rouge', uni=None), 'Fonds': dict(atlas='fond', uni=None)}
for c, s in A.items():
    PIECES['Couronnes_'+c] = dict(atlas='dynamo'); PIECES['Dynamo_Grande_'+c] = dict(atlas='dynamo', pivot=(G[0],.30*s,G[1])); PIECES['Dynamo_Petite_'+c] = dict(atlas='dynamo', pivot=(P[0],.35*s,P[1]))
    PIECES['Interrupteur_'+c] = dict(atlas='fusible', pivot=(1.72,.38*s,-.28)); PIECES['Brides_'+c] = dict(atlas='fusible')
    for k, x in enumerate((2.215,2.423,2.631)): PIECES['Fusible_%s%d' % (c, k+1)] = dict(atlas='fusible', pivot=(x,.235*s,-.01)); PIECES['Verre_%s%d' % (c, k+1)] = dict(atlas='brule' if k == 0 else 'verre', pivot=(x,.235*s,-.01), **(dict(uni=((0,0,0),0,1)) if k == 0 else dict(verre=True)))
PIECES['Voyants']['uni'] = ((1,.03,.01), 2, 1); PIECES['Fonds']['uni'] = ((.02,.12,1), .06, 1)
DEMELER = {'bouche': ((110, 113, 128, 131), (.55, .54, .52))}      # tiges rouges
def avant_cuisson(H):
    """Le fil du bois a un grain plus fin qu'un pixel de l'image : on l'elargit pour qu'il reste visible."""
    n = 0
    for m in {s.material for h in H for s in h.material_slots if s.material and s.material.name.startswith('bois calcine')}:
        for x in m.node_tree.nodes:
            if x.type == 'MAPPING' and abs(x.inputs['Scale'].default_value[2]-24) < .1: x.inputs['Scale'].default_value = (.6, 8, 12); n += 1
            if x.type == 'BUMP': x.inputs['Distance'].default_value *= 3      # meme creux malgre le grain plus large
    print('CTRL fil du bois elargi', n)
TAILLES = dict(tole=1024); TAILLE = 1024
ATTACHES = dict(Electrode=(5.66,0,0), Griffe_1=(6.62,-.17,.30), Griffe_2=(6.62,.17,.30), Griffe_3=(6.62,-.17,-.30), Griffe_4=(6.62,.17,-.30), Bouche=(6.6,0,0), MainDroite=(2.0,0,-1.05), MainGauche=(4.5,0,-1.1), Visee=(3.82,0,.78), Arc_Dynamo_G=(3.51,.44,-.07), Arc_Dynamo_D=(3.51,-.44,-.07))
def dans(i, *p): return any(a <= i <= b for a, b in p)
def cote(i, d, g):
    """Rang dans la suite de droite ou de gauche, sinon None."""
    return ('D', i-d[0]) if d[0] <= i <= d[1] else ('G', i-g[0]) if g[0] <= i <= g[1] else None
def piece(i):
    """None : eclairs et gaines, refaits en effets dans Roblox."""
    if dans(i, (144,162), (176,180), (187,191), (306,312), (504,508), (515,519), (634,640)): return None
    q = cote(i, (164,191), (492,519))
    if q:
        c, k = q; n = 1 if k < 6 else 2 if k < 17 else 3; j = k-(0 if n == 1 else 6 if n == 2 else 17)
        return ('Verre_%s%d' if j == 1 else 'Fusible_%s%d') % (c, n)
    q = cote(i, (192,217), (520,545))
    if q: return 'Brides_'+q[0]
    q = cote(i, (218,305), (546,633))
    if q:
        c, k = q
        if k in (1, 47): return 'Fonds'
        if k == 0 or 2 <= k <= 11 or k == 46 or 48 <= k <= 57: return 'Couronnes_'+c
        return ('Dynamo_Grande_' if k < 46 else 'Dynamo_Petite_')+c
    if i in (82,83): return 'Interrupteur_D'
    if i in (458,459): return 'Interrupteur_G'
    if i in (34,410): return 'Vitres'
    if i in (86,462): return 'Voyants'
    if i == 104: return 'Detente'
    if i in (105,106,107): return 'Electrode'
    if dans(i, (108,125), (478,484)): return 'Bras_Haut'
    if dans(i, (126,143), (485,491)): return 'Bras_Bas'
    if dans(i, (313,325), (641,650)): return 'Crosse'
    if i in (30,33) or dans(i, (35,48), (361,362), (409,424), (665,666)): return 'Cabine'
    if i == 31 or dans(i, (49,65), (67,81), (84,84), (355,360)): return 'Tole_D'
    if i == 32 or dans(i, (425,441), (443,457), (460,460), (659,664)): return 'Tole_G'
    if dans(i, (326,354), (651,658)): return 'Avant'
    if i in (0,1) or dans(i, (2,27), (363,371), (385,408)): return 'Canon'
    if dans(i, (28,29), (66,66), (85,85), (87,103), (163,163), (372,384), (442,442), (461,461), (463,477), (667,674)): return 'Corps'
    raise ValueError(i)
def classe(i, nom): return 1 if nom.startswith(('ressort','crosse evidee','griffe','coup de fouet','sangle','pontet','isolateur')) else 0
CAGES = {0: .014, 1: .024}
_G = 'armes/52C-catenaire/rendus/final-complet/'
REFERENCES = {'gauche': dict(image=_G+'gauche.png'), 'joueur': dict(image=_G+'joueur.png', d=(-9,-8.6,4.4), zoom=1.15)}
def decor(arme, vue, c, cam):
    if vue != 'joueur': return
    b = arme.bpy; l = b.data.objects.new('l', b.data.lights.new('l','AREA')); l.data.energy = 900; l.data.size = 1.6; l.data.color = (1,.93,.84); b.context.scene.collection.objects.link(l); l.location = (-3,-6,6); l.rotation_euler = (arme.Vector(c)-l.location).to_track_quat('-Z','Y').to_euler()
def apres(arme, f): arme.eclat(f)      # halo bleu ajoute sur l'image, comme dans arme.py