# Textures détaillées (procédurales) : une recette différente par matière, une usure commune par-dessus.
from pieces import *

def onde(g, ech, dist=0, det=2, dir='X', etire=(1,1,1), rot=(0,0,0)):
    mp = g.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = etire; mp.inputs['Rotation'].default_value = rot; g.l(g.pos.outputs['Position'], mp.inputs['Vector'])
    w = g.n('ShaderNodeTexWave'); w.wave_type = 'BANDS'; w.bands_direction = dir
    for k, v in (('Scale',ech),('Distortion',dist),('Detail',det)): w.inputs[k].default_value = v
    g.l(mp.outputs[0], w.inputs['Vector']); return w.outputs[1]
def cellules(g, ech, bord=False, etire=(1,1,1)):
    mp = g.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = etire; g.l(g.pos.outputs['Position'], mp.inputs['Vector'])
    v = g.n('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE' if bord else 'F1'; v.inputs['Scale'].default_value = ech
    g.l(mp.outputs[0], v.inputs['Vector']); return v.outputs['Distance']
def degrade(g, f, pts):
    r = g.n('ShaderNodeValToRGB'); e = r.color_ramp.elements
    while len(e) < len(pts): e.new(.5)
    for q, (p, c) in zip(e, pts): q.position = p; q.color = (*c, 1)
    g.l(f, r.inputs[0]); return r.outputs[0]
def axe(g, i):
    s = g.n('ShaderNodeSeparateXYZ'); g.l(g.pos.outputs['Position'], s.inputs[0]); return s.outputs[i]
def x_(c, k): return tuple(min(1, v*k) for v in c)

ROUILLE = (.17,.05,.016)
def usee(nom, base, nu=(.55,.54,.52), usure=1., rouille=.4, crasse=.85, appret=None, coul=.4, givre=None, force=.4, dist=.012, coat=0):
    """base(g) -> couleur, rugosité, métal, hauteur. appret : couche visible autour des éclats de peinture."""
    g = G(nom); c, r, me, h = base(g); gros = g.bruit(2.2); fin = g.bruit(14); ec = g.bruit(7, 12, .72)
    ar = g.rampe(g.aretes(.055 if appret else .035), .008, .10 if appret else .13)
    ray = g.op('MULTIPLY', g.rampe(g.bruit(5, 3, .5, (1.2,9,26)), .665, .70), g.rampe(gros, .5, .6))
    if appret:
        s = g.op('ADD', g.op('MULTIPLY', ar, .42*usure), g.op('ADD', g.op('MULTIPLY', ec, .62), g.op('MULTIPLY', g.rampe(gros, .52, .7), .10)))
        m1 = g.rampe(s, .420, .432); m2 = g.op('MAXIMUM', g.rampe(s, .452, .465), ray)
        c = g.mel(m1, c, appret); c = g.mel(m2, c, g.mel(g.rampe(fin, .4, .6), nu, x_(nu, .45)))
        r = g.op('ADD', r, g.op('MULTIPLY', g.op('SUBTRACT', m1, m2), .3)); me = g.op('ADD', me, m2)
        h = g.op('ADD', g.op('MULTIPLY', h, .3), g.op('MULTIPLY', g.op('SUBTRACT', 1., g.op('ADD', g.op('MULTIPLY', m1, .5), g.op('MULTIPLY', m2, .5))), .65))
    else:
        m = g.op('MULTIPLY', g.op('ADD', g.op('MULTIPLY', ar, g.rampe(fin, .36, .56, .2, 1)), ray), usure); c = g.mel(m, c, nu); r = g.op('SUBTRACT', r, g.op('MULTIPLY', m, .12))
    cr = g.op('MULTIPLY', g.rampe(g.creux(), .12, .6), g.rampe(fin, .3, .6, .4, 1))
    ro = g.op('MULTIPLY', g.op('MULTIPLY', g.rampe(g.op('ADD', g.op('MULTIPLY', gros, .8), g.op('MULTIPLY', cr, .25)), .45, .6), g.rampe(ec, .46, .62)), rouille)
    co = g.op('MULTIPLY', g.op('MULTIPLY', g.rampe(g.bruit(4, 5, .6, (3.5,3.5,.35)), .54, .72), g.rampe(gros, .4, .6)), coul)
    c = g.mel(ro, c, g.mel(g.rampe(fin, .35, .65), ROUILLE, (.33,.12,.03))); c = g.mel(co, c, (.07,.028,.012)); c = g.mel(g.op('MULTIPLY', cr, crasse), c, (.011,.009,.007))
    r = g.op('ADD', r, g.op('MULTIPLY', g.op('ADD', ro, cr), .4)); me = g.op('SUBTRACT', me, g.op('ADD', ro, g.op('MULTIPLY', cr, .6)))
    h = g.op('ADD', h, g.op('MULTIPLY', ro, .25))
    if givre:
        cri = g.bruit(9, 12, .75); gi = g.rampe(g.op('ADD', g.rampe(axe(g,0), givre[0], givre[1], 0, .5), g.op('MULTIPLY', cri, .5)), .5, .68)
        ai = g.rampe(g.bruit(26, 10, .8), .38, .60); gi = g.op('MULTIPLY', gi, g.rampe(g.bruit(60,4), .3, .6, .55, 1))
        if len(givre) > 2:                      # neige posee sur le dessus
            sn = g.n('ShaderNodeSeparateXYZ'); g.l(g.pos.outputs['Normal'], sn.inputs[0]); gi = g.op('MAXIMUM', gi, g.op('MULTIPLY', g.rampe(g.op('ADD', g.op('MULTIPLY', sn.outputs[2], .55), g.op('MULTIPLY', cri, .75)), .52, .68), givre[2]))
        c = g.mel(gi, c, g.mel(ai, (.93,.97,1.), (.50,.69,.80))); r = g.op('ADD', r, g.op('MULTIPLY', gi, .3)); me = g.op('SUBTRACT', me, gi); h = g.op('ADD', h, g.op('MULTIPLY', gi, g.op('SUBTRACT', 1., g.op('MULTIPLY', ai, .5))))
    for v, k in ((c,'Base Color'),(r,'Roughness'),(me,'Metallic')): g.l(v, g.p.inputs[k])
    if coat: g.l(g.op('MULTIPLY', g.op('SUBTRACT', 1., g.op('ADD', cr, ro)), coat), g.p.inputs['Coat Weight']); g.p.inputs['Coat Roughness'].default_value = .12
    g.relief(h, force, dist); return g.m

def cst(g, v): n = g.n('ShaderNodeValue'); n.outputs[0].default_value = v; return n.outputs[0]

def peinture(nom, col, appret=(.24,.07,.035), **k):
    def b(g):
        c = g.mel(g.rampe(g.bruit(1.6,5), .35, .65), col, x_(col,.6)); c = g.mel(g.op('MULTIPLY', g.rampe(g.bruit(40,3), .6, .72), .35), c, x_(col,1.8))
        return c, g.rampe(g.bruit(6), .3, .7, .28, .5), cst(g,0), g.op('MULTIPLY', g.bruit(48,2), .5)
    return usee(nom, b, **{**dict(appret=appret, usure=1.1, rouille=.7, coul=.55, force=.55, dist=.014), **k})
def danger(nom):
    def b(g):
        s = g.rampe(onde(g, 1.5, rot=(0,.785,0)), .48, .52); return g.mel(s, (.62,.33,.012), (.014,.013,.012)), g.rampe(g.bruit(6), .3, .7, .35, .55), cst(g,0), g.op('MULTIPLY', g.bruit(48,2), .5)
    return usee(nom, b, appret=(.35,.33,.28), usure=1.2, rouille=.6)
def fonte(nom, col=(.05,.053,.058), **k):
    def b(g): n = g.bruit(38,4,.7); return g.mel(g.rampe(g.bruit(3), .3, .7), col, x_(col,.55)), g.rampe(n, .3, .7, .42, .68), cst(g,.9), n
    return usee(nom, b, **{**dict(nu=(.36,.36,.36), usure=.9, rouille=.45, force=.6, dist=.02), **k})
def brosse(nom, col=(.17,.18,.19), rug=.3, e=(1.2,55,55), **k):
    def b(g): n = g.bruit(3, 4, .6, e); return g.mel(g.rampe(n, .35, .65), x_(col,.75), x_(col,1.35)), g.rampe(n, .3, .7, rug-.08, rug+.14), cst(g,1), g.op('MULTIPLY', n, .6)
    return usee(nom, b, **{**dict(rouille=.35, force=.3), **k})
def bleui(nom, x0, x1, fond=(.055,.06,.07), **k):
    """Acier chauffé : gris, paille, pourpre, bleu, puis suie vers la bouche."""
    def b(g):
        t = g.op('ADD', g.rampe(axe(g,0), x0, x1, 0, .9), g.op('MULTIPLY', g.bruit(3,6), .1)); n = g.bruit(3,4,.6,(55,2,2))
        c = degrade(g, t, [(0,fond),(.22,x_(fond,1.6)),(.38,(.36,.22,.08)),(.52,(.21,.08,.10)),(.64,(.08,.065,.22)),(.78,(.045,.12,.28)),(.93,(.05,.055,.065)),(1,(.012,.012,.012))])
        return g.mel(g.op('MULTIPLY', g.rampe(n,.3,.7), .35), c, x_(fond,.6)), g.rampe(n, .3, .7, .2, .36), cst(g,1), g.op('MULTIPLY', n, .4)
    return usee(nom, b, **{**dict(rouille=.2, usure=.7, coul=.15, force=.25), **k})
def damas(nom, **k):
    def b(g):
        w = onde(g, 9, 26, 6, 'Z', (.6,1.,1.4)); s = g.rampe(w, .1, .9); return g.mel(s, (.27,.275,.28), (.47,.47,.465)), g.rampe(w, .2, .8, .32, .18), cst(g,1), g.op('MULTIPLY', s, .3)
    return usee(nom, b, **{**dict(nu=(.9,.9,.88), usure=1.3, rouille=.28, coul=.1, crasse=.6, force=.16), **k})
def nickel(nom, col=(.52,.52,.50), **k):
    def b(g): p = g.rampe(g.bruit(55,3), .66, .72); return g.mel(p, col, (.05,.035,.025)), g.rampe(g.bruit(9), .3, .7, .1, .3), cst(g,1), g.op('SUBTRACT', 1., p)
    return usee(nom, b, **{**dict(nu=(.85,.85,.83), rouille=.4, usure=.7, force=.2), **k})
def patine(nom, col, vert=.6, martele=0, oxyde=(.10,.33,.25), nu=(.85,.55,.28), **k):
    """Laiton, cuivre ou bronze : taches brunes, vert-de-gris dans les creux, coups de marteau en option."""
    def b(g):
        t = g.bruit(3.5,8,.7); c = g.mel(g.rampe(t, .38, .62), col, x_(col,.4)); c = g.mel(g.op('MULTIPLY', g.rampe(g.bruit(16,4), .58, .66), .5), c, x_(col,.2))
        v = g.op('MULTIPLY', g.op('ADD', g.rampe(g.creux(.35), .1, .45), g.rampe(g.bruit(2.8,10,.7), .60, .68)), g.op('MULTIPLY', g.rampe(g.bruit(20,6), .42, .56), vert))
        c = g.mel(v, c, g.mel(g.rampe(g.bruit(30), .4, .6), oxyde, x_(oxyde,.5)))
        h = g.op('MULTIPLY', v, .5)
        if martele: h = g.op('ADD', h, g.op('MULTIPLY', g.op('POWER', cellules(g, martele), 2.), 1.))
        return c, g.op('ADD', g.rampe(t, .3, .7, .2, .4), g.op('MULTIPLY', v, .4)), g.op('SUBTRACT', 1., v), h
    return usee(nom, b, **{**dict(nu=nu, rouille=0, coul=.2, usure=.9, force=.55 if martele else .3, dist=.05 if martele else .012), **k})
def noyer(nom, col=(.085,.032,.013), quad=False, coat=.55, **k):
    """Noyer verni, veiné ; quad : quadrillage de crosse taillé."""
    def b(g):
        v = onde(g, .9, 7, 4, 'Z', (.22,1.,1.3)); f = g.bruit(9,5,.7,(.8,16,24)); c = g.mel(g.rampe(v,.2,.8), x_(col,.35), x_(col,1.7)); c = g.mel(g.op('MULTIPLY', g.rampe(f,.54,.68),.7), c, x_(col,.18))
        r = g.rampe(f, .3, .7, .3, .55); h = g.op('MULTIPLY', g.op('SUBTRACT', 1., g.rampe(f,.52,.7)), .5)
        if quad:
            q = g.op('MULTIPLY', g.rampe(onde(g, 6.5, rot=(0,.6,0)), .12, .6), g.rampe(onde(g, 6.5, rot=(0,-.6,0)), .12, .6)); c = g.mel(q, x_(col,.15), c); h = q; r = g.op('ADD', r, .12)
        return c, r, cst(g,0), h
    return usee(nom, b, **{**dict(nu=(.24,.13,.065), rouille=0, coul=.35, coat=0 if quad else coat, force=.6 if quad else .35, dist=.03 if quad else .014), **k})
def craquele(nom, col=(.62,.57,.45), **k):
    def b(g):
        e = g.op('MINIMUM', g.rampe(cellules(g, 4.2, True, (1,1,1)), 0, .012, .25, 1), g.rampe(cellules(g, 15, True), 0, .018, .72, 1)); c = g.mel(g.rampe(g.bruit(2.5,6),.35,.7), col, (.45,.33,.18)); return g.mel(e, (.055,.03,.016), c), cst(g,.13), cst(g,0), e
    return usee(nom, b, **{**dict(nu=(.35,.29,.22), usure=.5, rouille=.15, coat=1, force=.18), **k})
def bakelite(nom, col=(.10,.022,.010), **k):
    def b(g): n = g.bruit(2.5,8,.75,(1,1.6,2.6)); return g.mel(g.rampe(n,.38,.62), x_(col,.25), x_(col,1.5)), g.rampe(g.bruit(12),.3,.7,.16,.32), cst(g,0), g.op('MULTIPLY', g.bruit(30),.3)
    return usee(nom, b, **{**dict(nu=(.26,.11,.06), rouille=0, coul=.2, usure=.6, coat=.9, force=.12), **k})
def osier(nom, cx, col=(.30,.165,.06)):
    """Vannerie autour d'un axe vertical passant par x=cx."""
    def b(g):
        X = g.n('ShaderNodeMath', operation='SUBTRACT'); g.l(axe(g,0), X.inputs[0]); X.inputs[1].default_value = cx
        def m(o, a, b=None):
            q = g.n('ShaderNodeMath', operation=o)
            for i, v in enumerate((a,b)):
                if v is None: continue
                if isinstance(v,(int,float)): q.inputs[i].default_value = v
                else: g.l(v, q.inputs[i])
            return q.outputs[0]
        th = m('ARCTAN2', axe(g,1), X.outputs[0]); rg = m('MULTIPLY', axe(g,2), 46.); sz = m('SINE', rg); st = m('SINE', m('MULTIPLY', th, 22.)); w = m('ABSOLUTE', m('ADD', m('MULTIPLY', sz, .45), m('MULTIPLY', m('MULTIPLY', st, sz), .55)))
        n = g.bruit(12,6,.6,(1,1,5)); return g.mel(g.rampe(w, .0, .45), x_(col,.12), g.mel(g.rampe(n,.35,.65), x_(col,.6), x_(col,1.4))), cst(g,.6), cst(g,0), g.rampe(w, 0, .9)
    return usee(nom, b, nu=(.42,.27,.13), rouille=0, usure=.4, coul=.3, force=.9, dist=.05)
def tresse(nom, c1=(.20,.02,.015), c2=(.02,.018,.017)):
    def b(g):
        a = onde(g, 7, rot=(0,.785,0)); q = onde(g, 7, rot=(0,-.785,0)); h = g.op('MULTIPLY', g.op('ADD', a, q), .5); return g.mel(g.rampe(g.op('MULTIPLY', a, q), .3, .5), c1, c2), cst(g,.75), cst(g,0), h
    return usee(nom, b, nu=x_(c1,2), rouille=0, usure=.4, force=.8, dist=.02)
def gomme(nom):
    def b(g): n = g.bruit(60,3); return g.mel(g.rampe(g.bruit(4,8),.45,.7), (.012,.012,.013), (.045,.041,.036)), g.rampe(n,.3,.7,.5,.75), cst(g,0), n
    return usee(nom, b, nu=(.09,.085,.08), rouille=0, usure=.7, coul=.1, force=.35)
def cuir_grain(nom, col=(.075,.030,.014)):
    def b(g): v = g.rampe(cellules(g, 95, True), 0, .16); n = g.bruit(5); return g.mel(v, x_(col,.62), g.mel(g.rampe(n,.35,.65), col, x_(col,2.4))), g.rampe(n,.3,.7,.38,.62), cst(g,0), v
    return usee(nom, b, nu=(.30,.17,.09), rouille=0, usure=.9, coul=.3, coat=.15, force=.35, dist=.015)
def verre_sale(nom):
    m = verre_mat(); m.name = nom; return m

def matieres_pro(**autres):
    """Remplace toutes les matières de base ; `autres` = matières propres à l'arme."""
    matieres()
    M.update(ACIER=brosse('acier brosse'), CANON=bleui('canon bleui', 3.6, 6.8), NOIR=fonte('fonte'), VIF=nickel('nickel'), LAME=damas('damas'), POINTE=damas('damas pointes', usure=1.6),
      LAITON=patine('laiton patine', (.50,.29,.085), .35, nu=(.88,.66,.32)), CUIVRE=patine('cuivre oxyde', (.52,.17,.075), .75, nu=(.92,.48,.28)), BRONZE=patine('bronze martele', (.30,.165,.055), .55, 9, nu=(.75,.52,.24)),
      CREME=peinture('peinture creme', (.50,.43,.28), rouille=.95), SARCELLE=peinture('peinture sarcelle', (.018,.12,.14), (.40,.35,.25)), BRIQUE=peinture('peinture brique', (.33,.030,.016), (.36,.32,.25)), OLIVE=peinture('peinture olive', (.085,.10,.038), (.24,.07,.035)),
      CERAM=craquele('porcelaine craquelee'), BOIS=noyer('noyer verni'), GRIP=noyer('noyer quadrille', quad=True), CUIR=cuir_grain('cuir'), GOMME=gomme('caoutchouc'), DANGER=danger('bande danger'),
      TRESSE=tresse('gaine tressee'), SOUDURE=bleui('soudure', 0, 7, (.13,.12,.12), usure=.8), BAKE=bakelite('bakelite'), CIRE=simple('cire', (.28,.012,.01), .28), PAPIER=simple('papier', (.48,.40,.26), .8))
    M.update(autres)

# ---------- pièces de détail ----------
def _face(o, y): o.rotation_euler = (0, 0, -pi/2 if y < 0 else pi/2); return o
def rivets(p0, p1, n, y, r=.024, mat='ACIER'):
    for k in range(n):
        t = k/max(1,n-1); _face(tour([(-.01,r),(.008,r*.95),(.018,r*.6),(.022,.002)], M[mat], (p0[0]+(p1[0]-p0[0])*t, y, p0[1]+(p1[1]-p0[1])*t), n=14, nom='rivet'), y)
def soudure(pts, r=.026, mat='SOUDURE'):
    bm = bmesh.new(); pts = [Vector(p) for p in pts]
    for a, b in zip(pts, pts[1:]):
        n = max(2, int((b-a).length/(r*.62)))
        for k in range(n):
            p = a.lerp(b, k/n)+Vector((random.uniform(-1,1),random.uniform(-1,1),random.uniform(-1,1)))*r*.13
            bmesh.ops.create_icosphere(bm, subdivisions=2, radius=r*random.uniform(.85,1.12), matrix=Matrix.Translation(p))
    me = bpy.data.meshes.new('soudure'); bm.to_mesh(me); bm.free(); return lier(me, 'soudure', M[mat])
def boulon(x, y, z, r=.05, mat='VIF', L=.05):
    _face(tour([(-.01,r*1.65),(.012,r*1.65),(.016,r*1.55)], M['ACIER'], (x,y,z), n=28, nom='rondelle'), y)
    s = -1 if y < 0 else 1; o = _face(tour([(0,r*1.2),(.045,r*1.2),(.055,r*1.05)], M[mat], (x,y+s*.014,z), n=6, nom='ecrou'), y); o.rotation_euler[1] = 0
    _face(ondule(0, .055+L, r*.55, r*.10, 7, 'ACIER', (x,y+s*.014,z), seg=16), y)
def plaque(x, z, w, h, y, lignes, mat='LAITON', t=.07, enc='VIDE'):
    boite((x,y,z), (w,.022,h), M[mat], .008, nom='plaque gravee')
    for dz in (-1,1): boite((x,y-.012,z+dz*(h/2-.022)), (w-.05,.004,.006), M['VIDE'], 0)
    for dx in (-1,1): boite((x+dx*(w/2-.022),y-.012,z), (.006,.004,h-.05), M['VIDE'], 0); vis(x+dx*(w/2-.045), y-.008, z+h/2-.045, M['VIF'], M['VIDE'], .014); vis(x+dx*(w/2-.045), y-.008, z-h/2+.045, M['VIF'], M['VIDE'], .014)
    n = len(lignes)
    for i, s in enumerate(lignes): _ecrit(s, (x,y-.013,z+((n-1)/2-i)*(h-.08)/max(1,n)), t, M[enc])
def _ecrit(s, pos, taille, mat, police='bahnschrift.ttf', prof=.002):
    o = _texte0(s, pos, taille, mat, prof); f = os.path.join(r'C:\Windows\Fonts', police)
    if os.path.exists(f): o.data.font = bpy.data.fonts.load(f, check_existing=True)
    return o
def _texte0(s, pos, taille, mat, prof):
    import atelier; return atelier.texte(s, pos, taille, mat, prof)
def ressort(a, b, R, r, n, mat='ACIER'):
    a, b = Vector(a), Vector(b); d = (b-a); q = d.to_track_quat('X','Z'); pts = [tuple(a+q @ Vector((d.length*k/(n*8), R*math.cos(k*pi/4), R*math.sin(k*pi/4)))) for k in range(n*8+1)]
    return cable(pts, r, M[mat], nom='ressort', res=4)
def fusible(x, y, z, L=.42, r=.055, mat=None):
    tour([(-L/2+.05,r),(L/2-.05,r)], mat or M['CERAM'], (x,y,z), nom='fusible')
    for s in (-1,1): tour([(-.05,r*1.08),(-.04,r*1.18),(.04,r*1.18),(.05,r*1.08)], M['CUIVRE'], (x+s*(L/2-.03),y,z)); boite((x+s*(L/2-.03),y+.05,z), (.05,.06,r*2.9), M['LAITON'], .008, nom='pince')
def levier(x, y, z, L=.34, mat='BAKE'):
    boite((x+L*.35,y,z), (L*1.5,.015,.075), M['VIDE'], .01, nom='rainure'); boite((x+L*.9,y+.0,z), (L*.55,.03,.05), M['VIF'], .01, nom='verrou')
    cable([(x,y,z),(x-.01,y-.10,z-.01),(x-.03,y-.20,z-.05)], .032, M['VIF'], nom='levier'); sphere(.062, (x-.035,y-.235,z-.065), M[mat])
def ejection(x, y, z, w=.46, h=.17):
    boite((x,y,z), (w+.07,.022,h+.07), M['ACIER'], .012, nom='cadre'); boite((x,y-.008,z), (w,.012,h), M['VIDE'], .01)
    o = tour([(0,h*.36),(w*.62,h*.36),(w*.66,h*.28)], M['VIF'], (x-w*.42,y+.03,z), nom='culasse'); boite((x+w*.12,y-.018,z+h*.2), (.10,.02,.03), M['ACIER'], .006, nom='extracteur')
def hausse(x, z):
    boite((x,0,z+.03), (.46,.13,.05), M['ACIER'], .012); boite((x-.02,0,z+.085), (.38,.09,.022), M['VIF'], .006, (0,-.10,0), 'planchette')
    for k in range(8): boite((x-.15+k*.036,-.047,z+.088+k*.0034), (.005,.003,.022), M['VIDE'], 0)
    boite((x+.10,0,z+.115), (.07,.15,.05), M['ACIER'], .01, nom='curseur'); boite((x-.20,-.035,z+.14), (.025,.03,.075), M['NOIR'], .004); boite((x-.20,.035,z+.14), (.025,.03,.075), M['NOIR'], .004)
def anneau_visee(x, z, R=.12):
    tour([(0,.022),(.10,.018)], M['ACIER'], (x,0,z), 'Z'); tore(R, .014, M['ACIER'], (x,0,z+.10+R)); boite((x,0,z+.10+R), (.006,R*2,.006), M['VIF'], 0); boite((x,0,z+.10+R), (.006,.006,R*2), M['VIF'], 0); sphere(.012, (x,0,z+.10+R), M['ROUGE'])
def molette(x, y, z, r=.09, L=.07, mat='LAITON'):
    o = _face(tour([(0,r*.8),(.01,r*.93),(L-.01,r*.93),(L,r*.8)], M[mat], (x,y,z), nom='molette'), y); s = -1 if y < 0 else 1
    for k in range(26): t = 2*pi*k/26; boite((x+r*.94*math.cos(t),y+s*L/2,z+r*.94*math.sin(t)), (.012,L*.82,.012), M[mat], .003, (0,-t+.785,0), 'cran')
    boite((x,y+s*(L+.002),z+r*.4), (.012,.006,r*.7), M['ROUGE'], 0)
def ligature(x, r, y=0, z=0, n=6, ep=.011, mat='ACIER', pas=2.0):
    for k in range(n): tore(r+ep*.6, ep, M[mat], (x+k*ep*pas,y,z), (0,random.uniform(-.03,.03),0), 'ligature')
    cable([(x+n*ep*pas*.5,y-r-ep,z),(x+n*ep*pas*.5+.03,y-r-.05,z+.02),(x+n*ep*pas*.5+.02,y-r-.08,z-.02)], ep*.9, M[mat], nom='torsade')
def attache(x, z, y=0, s=-1):
    tour([(-.05,.035),(.05,.035)], M['ACIER'], (x,y,z), 'Y'); cable([(x-.09,y,z+s*.02),(x-.10,y,z+s*.13),(x,y,z+s*.19),(x+.10,y,z+s*.13),(x+.09,y,z+s*.02),(x,y,z)], .017, M['VIF'], nom='anneau de bretelle', cyc=True)
def cartouches(x, z, y, n, mat, pas=.115, h=.30, rot=0):
    boite((x+(n-1)*pas/2,y,z), (n*pas+.05,.03,h*.55), M['CUIR'], .012, (0,rot,0), 'cartouchiere')
    for k in range(n):
        px, pz = x+k*pas, z-math.sin(rot)*(k-(n-1)/2)*pas; tour([(-h/2,.040),(h*.30,.040),(h*.40,.036),(h*.5,.022)], mat, (px,y-.05,pz), 'Z', n=24, nom='cartouche'); tour([(-h/2-.02,.045),(-h/2+.07,.043)], M['LAITON'], (px,y-.05,pz), 'Z', n=24)
        cable([(px-.052,y-.01,pz),(px-.04,y-.075,pz),(px,y-.098,pz),(px+.04,y-.075,pz),(px+.052,y-.01,pz)], .022, M['CUIR'], nom='boucle')
def voyant(x, y, z, mat, r=.045):
    _face(tour([(0,r*1.5),(.025,r*1.5),(.035,r*1.2)], M['LAITON'], (x,y,z), n=24), y); sphere(r, (x,y-.035,z), mat); _face(tour([(0,r*1.05),(.03,r*1.05)], M['VIDE'], (x,y-.008,z)), y)
def interrupteur(x, y, z, lettre='I/O'):
    boite((x,y,z), (.17,.03,.26), M['BAKE'], .015); tour([(0,.032),(.03,.03)], M['VIF'], (x,y-.015,z), 'Y'); cable([(x,y-.03,z),(x+.01,y-.09,z+.03),(x+.015,y-.13,z+.05)], .018, M['VIF'], [.8,1,1.5]); _ecrit(lettre, (x,y-.017,z-.095), .05, M['PAPIER'])
def ailette_papillon(x, y, z, r=.05):
    _face(tour([(0,r*.7),(.06,r*.6)], M['LAITON'], (x,y,z), n=16), y)
    for s in (-1,1): boite((x+s*r*1.1,y-.05,z), (r*1.4,.018,r*.9), M['LAITON'], .008, (0,s*.35,0), 'papillon')
def volant(x, y, z, R=.14, mat='BRIQUE'):
    tore(R, .024, M[mat], (x,y,z), (0,0,pi/2)); [boite((x,y,z), (R*1.9,.026,.028), M[mat], .008, (0,a,0)) for a in (0,1.05,2.1)]; tour([(-.09,.035),(.03,.04)], M['LAITON'], (x,y,z), 'Y')
def etiquette(x, y, z, w, h, lignes, t=.06, rot=0):
    boite((x,y,z), (w,.008,h), M['PAPIER'], .003, (0,rot,0), 'etiquette')
    for i, s in enumerate(lignes): o = _ecrit(s, (x,y-.006,z+((len(lignes)-1)/2-i)*h/(len(lignes)+.4)), t, M['VIDE'], prof=.0008); o.rotation_euler = (pi/2, rot, 0)
