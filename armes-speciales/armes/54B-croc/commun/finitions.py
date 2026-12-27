# Partie 6 du Croc : la finition. Quatre propositions (A givre rampant, B veines de glace, C email des Halles, D laque de boucherie).
from textures import *
from textures import _ecrit
Z1, Z2 = .26, -.17

def libre(g, o, a, b):
    """Calcul sans limite a 1 (pour les lumieres)."""
    m = g.n('ShaderNodeMath', operation=o)
    for i, v in enumerate((a, b)):
        if isinstance(v, (int, float)): m.inputs[i].default_value = v
        else: g.l(v, m.inputs[i])
    return m.outputs[0]
def pres(g, c, r0, r1):
    d = g.n('ShaderNodeVectorMath', operation='DISTANCE'); g.l(g.pos.outputs['Position'], d.inputs[0]); d.inputs[1].default_value = c; return g.rampe(d.outputs['Value'], r0, r1, 1, 0)
def veines(m, ech=2.6, x0=4.3, x1=6.4, force=5, col=(.10,.45,.95)):
    """Ajoute a une matiere des felures lumineuses qui partent de la bouche et du tambour."""
    g = G.__new__(G); g.m = m; g.t = m.node_tree; g.p = next(n for n in g.t.nodes if n.type == 'BSDF_PRINCIPLED'); g.pos = g.n('ShaderNodeNewGeometry')
    b = g.n('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = 5; b.inputs['Detail'].default_value = 6; g.l(g.pos.outputs['Position'], b.inputs['Vector'])
    k = g.n('ShaderNodeVectorMath', operation='SCALE'); g.l(b.outputs[1], k.inputs[0]); k.inputs['Scale'].default_value = .13
    s = g.n('ShaderNodeVectorMath', operation='ADD'); g.l(g.pos.outputs['Position'], s.inputs[0]); g.l(k.outputs[0], s.inputs[1])
    v = g.n('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = ech; g.l(s.outputs[0], v.inputs['Vector']); e = v.outputs['Distance']
    z = g.op('MAXIMUM', g.rampe(axe(g,0), x0, x1, 0, 1), pres(g, (4.08,0,-1.11), .50, 1.10)); z = g.op('MULTIPLY', z, g.rampe(g.bruit(2.4,4), .40, .60, .04, 1))
    fin = g.op('MULTIPLY', g.rampe(e, .002, .017, 1, 0), z); halo = g.op('MULTIPLY', g.rampe(e, 0, .15, .10, 0), z)
    c = g.mel(fin, col, (.45,.85,1)); g.l(c, g.p.inputs['Emission Color']); g.l(libre(g, 'ADD', libre(g, 'MULTIPLY', fin, float(force)), libre(g, 'MULTIPLY', halo, 2.2)), g.p.inputs['Emission Strength'])
    return m

def matieres_fini(k):
    """Renvoie acier, canon, cuivre, fonte, fer forge."""
    acier = brosse('acier de boucherie', (.15,.16,.17), .3, rouille=.6, givre=(4.6,7.4)); cu = patine('cuivre givre', (.50,.16,.07), .7, nu=(.92,.48,.28), givre=(4.6,6.9)); fo = fonte('fonte givree', givre=(5.2,8.2))
    F = dict(vert=0, martele=13, nu=(.62,.62,.60), usure=1.25, rouille=.6, force=.28)
    if k == 'A':
        return acier, bleui('canon', 3.2, 9.5, givre=(3.7,6.5), usure=1.), cu, fo, patine('acier forge', (.13,.135,.145), **F, givre=(6.35,8.9))
    if k == 'B':
        noir = fonte('canon', (.030,.034,.040), rouille=.25, usure=1.1, nu=(.34,.36,.38)); F.update(rouille=.2, nu=(.45,.48,.52))
        return brosse('acier de boucherie', (.07,.075,.085), .3, rouille=.3), veines(noir), cu, fo, veines(patine('acier forge', (.055,.06,.07), **F), 2.2, 5.6, 7.0)
    if k == 'C':
        return acier, peinture('canon', (.50,.45,.32), usure=1.35, rouille=.9, coul=.8, givre=(5.0,7.3), coat=.4), cu, fo, patine('acier forge', (.13,.135,.145), **F, givre=(6.3,8.8))
    M['SARCELLE'] = peinture('laque rouge bati', (.20,.012,.010), (.28,.20,.12), usure=1.05, rouille=.5, coat=.6)
    return acier, peinture('canon', (.20,.012,.010), (.28,.20,.12), usure=1.0, rouille=.45, coat=.7, givre=(5.3,7.4)), cu, fo, patine('acier forge', (.10,.10,.105), **F, givre=(6.4,9.0))

def bague(x0, x1, mat, r=.209):
    for z in (Z1, Z2): tour([(x0,r-.003),(x0+.004,r),(x1-.004,r),(x1,r-.003)], M[mat], (0,0,z), n=64, nom='bague peinte')
def fentes_canon():
    for z in (Z1, Z2):
        for k in range(8):
            for s in (-1,1): boite((4.45+k*.13,s*.207,z+.03), (.07,.012,.022), M['VIDE'], .004)
def decor(k):
    from glaces import GL, lampe
    if k in 'AB': fentes_canon()
    if k == 'A':
        for _ in range(26):
            x = 4.9+random.random()**.6*1.3; h = random.uniform(.05,.24)*(x-4.3)/1.7; y = random.uniform(-.13,.13)
            tour([(0,.024),(h*.3,.016),(h*.7,.007),(h,.001)], GL['glacon'], (x,y,Z2-.205+abs(y)*.25), n=9, nom='glacon').rotation_euler = (0,pi/2,0)
    if k == 'B':
        for p, f in (((5.9,-.55,.05), 5), ((6.9,0,-.35), 5)): lampe(p, f, .2)
    if k == 'C':
        for a, b in ((4.22,4.40),(5.42,5.60)): bague(a, b, 'SARCELLE')
        for a in (4.45, 5.37): bague(a-.012, a+.012, 'BRIQUE')
        texte('CHAMBRE 3', (4.91,-.209,Z1+.055), .165, simple('pochoir', (.012,.085,.10), .55), .010)
    if k == 'D':
        M['OR'] = patine('or des vitrines', (.60,.36,.09), .12, nu=(.95,.72,.34), usure=.9)
        for a in (4.20,4.26,5.52,5.58): bague(a-.012, a+.012, 'OR', .213)
        texte('BOUCHERIE', (4.90,-.209,Z1+.055), .165, M['OR'], .010)
