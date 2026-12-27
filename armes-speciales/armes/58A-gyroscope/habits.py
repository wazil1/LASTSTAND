# Partie 6 : quatre habillages. Memes pieces, seules les matieres changent (appele juste apres mats()).
from textures import *
from gyro import bois_fin

def loin(g, d0, d1, a=1, b=0):
    """Force selon la distance au trou noir."""
    s = g.n('ShaderNodeVectorMath', operation='DISTANCE'); g.l(g.pos.outputs['Position'], s.inputs[0]); s.inputs[1].default_value = (2.75,0,.10); return g.rampe(s.outputs['Value'], d0, d1, a, b)
def luire(g, col, f, k):
    """f entre 0 et 1 (les operations de G sont bornees), k = force maximale."""
    if isinstance(col, tuple): g.p.inputs['Emission Color'].default_value = (*col,1)
    else: g.l(col, g.p.inputs['Emission Color'])
    g.l(g.rampe(f, 0, 1, 0, k), g.p.inputs['Emission Strength'])
def trait(g, w, a, b, e=.03): return g.op('MULTIPLY', g.rampe(w, a-e, a), g.op('SUBTRACT', 1., g.rampe(w, b, b+e)))

def atelier():
    """A. L'arme d'origine, trente ans de cave : peinture sarcelle ecaillee, rouille, laiton verdi."""
    M.update(SARCELLE=peinture('sarcelle ecaillee', (.014,.105,.125), (.46,.40,.27), usure=1.55, rouille=1.0, coul=.8, coat=.25), GRIFFE=fonte('barres rouillees', (.075,.078,.085), nu=(.50,.50,.49), usure=1.5, rouille=.95, coul=.6, force=.4, dist=.014),
      LAITON=patine('laiton verdi', (.50,.29,.09), .85, nu=(.90,.68,.34)), BRONZE=patine('bronze verdi', (.28,.15,.055), .9, nu=(.75,.52,.24)), CUIVRE=patine('cuivre verdi', (.50,.17,.075), 1.0, nu=(.92,.48,.28)))

def matiere_noire():
    """B. Matiere noire : laque noire ou passe une nebuleuse violette, metaux fumes."""
    def nebuleuse(nom, ech, f):
        def b(g):
            n = g.rampe(g.bruit(ech,3,.5), .42, .66); v = g.rampe(g.bruit(ech*2.1,9,.62,(1,.8,1.25)), .40, .70); t = g.op('POWER', g.op('MULTIPLY', n, v), 1.25); et = g.op('MULTIPLY', g.rampe(g.bruit(34,0), .76, .80), g.rampe(g.bruit(3,2), .45, .60))
            luire(g, degrade(g, t, [(0,(.05,.008,.22)),(.45,(.17,.022,.80)),(.85,(.42,.10,1.)),(1,(.75,.45,1.))]), g.op('ADD', g.op('ADD', t, .03), et), f)
            return g.mel(n, (.006,.005,.010), (.020,.008,.045)), cst(g,.13), cst(g,0), g.op('MULTIPLY', g.bruit(40,2), .1)
        return usee(nom, b, nu=(.34,.32,.38), usure=.8, rouille=0, coul=0, crasse=.5, coat=1, force=.12)
    M.update(SARCELLE=nebuleuse('nebuleuse', 1.25, 2.4), BAKE=nebuleuse('nebuleuse poignee', 1.5, 1.3), GRIFFE=brosse('acier fume', (.075,.072,.090), .24, (1.2,40,40), nu=(.62,.58,.70), rouille=0, coul=.1),
      LAITON=nickel('nickel noir', (.20,.185,.23), nu=(.75,.70,.82), rouille=0), BRONZE=nickel('nickel fume', (.15,.135,.19), nu=(.65,.60,.75), rouille=0), CUIVRE=nickel('cuivre violet', (.34,.12,.42), nu=(.85,.55,.95), rouille=0), VIF=nickel('nickel poli', (.42,.40,.47), rouille=0), FORGE=fonte('forge noire', (.030,.028,.036), nu=(.45,.42,.50), usure=1.2, rouille=0))

def fissures():
    """C. Le trou noir ronge l'arme : fonte noire fendue, violet dans les fentes, plus fort pres du coeur."""
    def fendu(nom, col, ech, d0, d1, met, etire=(1,1,1)):
        def b(g):
            j = g.op('SUBTRACT', 1., g.rampe(cellules(g, ech, True, etire), .0, .020)); k = g.op('SUBTRACT', 1., g.rampe(cellules(g, ech*2.4, True, etire), .0, .030)); zone = g.op('MULTIPLY', loin(g, d0, d1), g.rampe(g.bruit(1.3,4,.6), .47, .60))
            fe = g.op('MULTIPLY', g.op('MAXIMUM', j, g.op('MULTIPLY', k, g.rampe(g.bruit(2.6,3), .58, .66))), zone); ha = g.op('MULTIPLY', g.op('SUBTRACT', 1., g.rampe(cellules(g, ech, True, etire), .0, .22)), zone)
            luire(g, g.mel(fe, (.10,.010,.85), (.20,.030,1.)), g.op('ADD', fe, g.op('MULTIPLY', ha, .05)), 2.6); n = g.bruit(24,8,.7)
            return g.mel(g.rampe(n,.3,.7), x_(col,.55), x_(col,1.5)), g.rampe(n,.3,.7,.42,.72), cst(g,met), g.op('SUBTRACT', g.op('MULTIPLY', n, .5), fe)
        return usee(nom, b, nu=(.42,.42,.44), usure=1.1, rouille=.25, coul=.1, force=.7, dist=.03)
    M.update(SARCELLE=fendu('fonte fendue', (.030,.030,.037), 1.7, 1.55, 2.6, .5), GRIFFE=fendu('barres fendues', (.075,.075,.085), 1.5, 1.5, 3.3, 1., (.6,1,1)), FORGE=fonte('forge noire', (.040,.040,.046), nu=(.45,.45,.47), usure=1.2, rouille=.3),
      LAITON=patine('laiton brule', (.30,.17,.055), .15, nu=(.85,.62,.30)), BRONZE=patine('bronze brule', (.17,.09,.035), .15, nu=(.70,.46,.20)), CUIVRE=patine('cuivre brule', (.30,.10,.05), .2, nu=(.90,.46,.26)), BAKE=bakelite('bakelite noire', (.022,.014,.014)))

def email():
    """D. Email de metro : arabesques de laiton facon Guimard, email sarcelle entre les traits, barres d'acier noir gravees."""
    def cloison(nom, fond, met, rug, ech, niv, e, etire=(1,1,1), coat=0, rouille=.15):
        def b(g):
            w = g.bruit(ech, 0, .5, etire); l = None
            for q in niv: z = trait(g, w, q-e, q+e, .004); l = z if l is None else g.op('MAXIMUM', l, z)          # lignes de niveau d'un bruit doux : des coups de fouet
            p = g.rampe(g.bruit(2.2,5), .35, .65)
            return g.mel(l, g.mel(p, fond, x_(fond,.45)), (.72,.45,.14)), g.mel(l, (rug,)*3, (.24,)*3), g.op('MAXIMUM', l, met), l
        return usee(nom, b, nu=(.86,.64,.32) if not met else (.55,.55,.56), usure=.55, rouille=rouille, coul=.2, crasse=.7, coat=coat, force=.6, dist=.022)
    M.update(SARCELLE=cloison('email sarcelle', (.006,.085,.098), 0., .10, 1.9, (.36,.43,.50,.57,.64), .008, (1,.5,1), .9), GRIFFE=cloison('acier noir grave', (.040,.044,.055), 1., .30, 1.3, (.42,.56), .006, (.55,1,1)), FORGE=brosse('acier noir', (.045,.048,.056), .32, nu=(.50,.50,.52), rouille=.15),
      LAITON=patine('laiton propre', (.62,.39,.12), .10, nu=(.95,.75,.40)), BRONZE=patine('bronze propre', (.42,.235,.075), .1, nu=(.88,.62,.30)), CUIVRE=patine('cuivre propre', (.62,.22,.10), .15, nu=(.95,.52,.32)), BAKE=bois_fin('palissandre', (.060,.016,.009)))
