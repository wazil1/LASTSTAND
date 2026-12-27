# Partie 2 du Croc : la glace. Quatre propositions (A pain nu, B main prise, C tambour, D eclatement), logees dans la boucle arriere de l'esse.
from textures import *
CX, CZ = 4.08, -1.06

# ---------- matieres ----------
def glace_vraie(nom='glace vraie', teinte=(.80,.94,1.), dens=1.1, voile=.5, lueur=None):
    """Glace transparente : plaques givrees et aretes blanches en surface, bleu en profondeur. lueur = (centre, rayon, force)."""
    g = G(nom); p = g.p.inputs; n = g.bruit(5, 8, .65); f = g.bruit(26, 5, .6)
    ar = g.op('MULTIPLY', g.rampe(g.aretes(.09), .01, .14), g.rampe(f, .3, .6, .3, 1))
    v = g.op('MAXIMUM', g.op('MULTIPLY', g.rampe(n, .53, .68), voile), g.op('MULTIPLY', ar, .8))
    g.l(g.mel(v, teinte, (.90,.96,1.)), p['Base Color']); g.l(g.rampe(v, 0, .8, .03, .6), p['Roughness'])
    g.l(g.rampe(v, 0, 1, 1, .25), p['Transmission Weight']); p['IOR'].default_value = 1.24
    a = g.n('ShaderNodeVolumeAbsorption'); a.inputs['Color'].default_value = (.22,.62,.92,1); a.inputs['Density'].default_value = dens
    g.l(a.outputs[0], next(x for x in g.t.nodes if x.type == 'OUTPUT_MATERIAL').inputs['Volume'])
    if lueur:
        c, r, k = lueur; d = g.n('ShaderNodeVectorMath', operation='DISTANCE'); g.l(g.pos.outputs['Position'], d.inputs[0]); d.inputs[1].default_value = c
        p['Emission Color'].default_value = (.12,.55,1,1); g.l(g.op('POWER', g.rampe(d.outputs['Value'], 0, r, 1, 0), 2.), p['Emission Strength'])
        if k != 1: m = g.n('ShaderNodeMath', operation='MULTIPLY'); g.l(g.op('POWER', g.rampe(d.outputs['Value'], 0, r, 1, 0), 2.), m.inputs[0]); m.inputs[1].default_value = k; g.l(m.outputs[0], p['Emission Strength'])
    g.relief(g.op('ADD', g.op('MULTIPLY', n, .7), g.op('MULTIPLY', f, .25)), .55, .05); return g.m

def nuage(nom, force=.8, seuil=(.42,.66), col=(.22,.62,1.)):
    """Coeur blanc laiteux : trame de bulles, a demi transparente."""
    g = G(nom); p = g.p.inputs; n = g.bruit(6, 10, .7, (1,1,.45)); lw = g.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value = .5; a = g.op('MULTIPLY', g.rampe(n, *seuil), g.rampe(lw.outputs['Facing'], .25, .85, 1, 0))
    p['Base Color'].default_value = (.86,.94,1,1); p['Roughness'].default_value = .9; g.l(a, p['Alpha'])
    p['Emission Color'].default_value = (*col, 1); p['Emission Strength'].default_value = force; return g.m

def felure():
    g = G('felure'); p = g.p.inputs; e = g.rampe(cellules(g, 5, True), 0, .10, 1, 0); n = g.rampe(g.bruit(9, 8, .7), .42, .7)
    tc = g.n('ShaderNodeTexCoord'); ln = g.n('ShaderNodeVectorMath', operation='LENGTH'); g.l(tc.outputs['Object'], ln.inputs[0])
    g.l(g.op('MULTIPLY', g.op('MAXIMUM', g.op('MULTIPLY', e, .6), g.op('MULTIPLY', n, .4)), g.rampe(ln.outputs['Value'], .08, .34, 1, 0)), p['Alpha'])
    p['Base Color'].default_value = (.92,.97,1,1); p['Emission Color'].default_value = (.35,.75,1,1); p['Emission Strength'].default_value = .4; p['Roughness'].default_value = .3; return g.m

def lampe(pos, force, r=.08, col=(.25,.65,1)):
    l = bpy.data.lights.new('lueur', 'POINT'); l.energy = force; l.color = col; l.shadow_soft_size = r
    o = bpy.data.objects.new('lueur', l); bpy.context.scene.collection.objects.link(o); o.location = pos; return o

# ---------- formes ----------
def taille_bloc(c, t, mat, n=22, garde=(.80,.97), nom='pain de glace', bev=.012):
    """Bloc debite au pic : un pave dont les aretes et les coins sont casses par des coupes planes."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=t, verts=bm.verts); d = Vector(t)/2
    for _ in range(n):
        k = random.choice((2,2,3)); s = [random.choice((-1,1))*random.uniform(.5,1) for _ in range(3)]
        if k == 2: s[random.randrange(3)] *= random.uniform(0,.12)
        no = Vector((s[0]/t[0], s[1]/t[1], s[2]/t[2])).normalized(); h = sum(abs(no[i])*d[i] for i in range(3))
        r = bmesh.ops.bisect_plane(bm, geom=bm.verts[:]+bm.edges[:]+bm.faces[:], plane_co=no*h*random.uniform(*garde), plane_no=no, clear_outer=True)
        e = [x for x in r['geom_cut'] if isinstance(x, bmesh.types.BMEdge)]
        if e: bmesh.ops.edgeloop_fill(bm, edges=e)
    o = depuis_bm(bm, nom, mat, bev, 2); o.location = c; return o

def coeur(c, t, force=.8, bulles=70):
    """Interieur du bloc : nuage blanc, felures, bulles etirees vers le bord."""
    m = nuage('coeur', force)
    for k, e in enumerate((1., .68)):
        o = sphere(.5, c, m, (t[0]*e, t[1]*e, t[2]*e), 'nuage'); s = o.modifiers.new('s','SUBSURF'); s.levels = s.render_levels = 1
        x = bpy.data.textures.new('n%d'%k,'CLOUDS'); x.noise_scale = .16; q = o.modifiers.new('d','DISPLACE'); q.texture = x; q.strength = .16
    b = simple('bulle', (.95,.98,1), .2, 0, (.6,.88,1), .6)
    for _ in range(bulles):
        d = Vector((random.gauss(0,1), random.gauss(0,1), random.gauss(0,1))).normalized(); p = Vector(c)+Vector((d.x*t[0], d.y*t[1], d.z*t[2]))*random.uniform(.42,.68); r = random.uniform(.004,.011)
        o = tour([(-r*4,.0008),(-r,r*.8),(0,r),(r,r*.7),(r*1.6,.0008)], b, p, n=8, nom='bulle'); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = d.to_track_quat('X','Z')

def felures(c, t, n=5):
    m = felure()
    for _ in range(n):
        bm = bmesh.new(); r = [random.uniform(.30,.62) for _ in range(9)]; vs = [bm.verts.new((r[k]*t[0]*math.cos(2*pi*k/9), 0, r[k]*t[2]*math.sin(2*pi*k/9))) for k in range(9)]; bm.faces.new(vs)
        me = bpy.data.meshes.new('felure'); bm.to_mesh(me); bm.free(); o = lier(me, 'felure', m)
        o.location = Vector(c)+Vector((random.uniform(-.1,.1), random.uniform(-.10,.02), random.uniform(-.15,.15))); o.rotation_euler = (random.uniform(-.5,.5), random.uniform(0,3), random.uniform(-.7,.7)); o.scale = (.72,.72,.72)

def cristal(p, d, L, r, mat, n=6):
    """Aiguille de glace a six pans, pointe taillee de travers."""
    o = tour([(-.05,r*.7),(L*.10,r),(L*.74,r*.86),(L,r*.02)], mat, p, n=n, nom='cristal', bev=r*.05); o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = Vector(d).normalized().to_track_quat('X','Z') @ Matrix.Rotation(random.uniform(0,1), 3, 'X').to_quaternion(); return o

def fondre(objs, mat, vox=.011, nom='chair'):
    """Soude plusieurs formes en une seule peau continue."""
    dg = bpy.context.evaluated_depsgraph_get(); bm = bmesh.new()
    for o in objs:
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); me.transform(o.matrix_world); bm.from_mesh(me); bpy.data.meshes.remove(me)
    for o in objs: bpy.data.objects.remove(o)
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free(); o = lier(me, nom, mat); me.materials.clear(); me.materials.append(mat)
    r = o.modifiers.new('r','REMESH'); r.mode = 'VOXEL'; r.voxel_size = vox; r.use_smooth_shade = True
    s = o.modifiers.new('l','SMOOTH'); s.iterations = 6; s.factor = .5; return o

def main_morte(c, k=1.):
    """Main de zombie, paume vers nous, doigts crispes contre la glace."""
    g = G('chair gelee'); n = g.bruit(9, 8, .7); g.l(g.mel(g.rampe(n,.35,.65), (.075,.095,.085), (.20,.23,.20)), g.p.inputs['Base Color']); g.p.inputs['Roughness'].default_value = .55; g.relief(n, .6, .02)
    P = lambda x, y, z: (c[0]+x*k, c[1]+y*k, c[2]+z*k); ob = []; ongles = []; M['ONGLE'] = simple('ongle', (.03,.028,.022), .35)
    def fil(pts, r, ra): ob.append(cable([P(*p) for p in pts], r*k, g.m, ra, res=10))
    bpy.context.view_layer.update()
    fil([(.03,.02,-.60),(.02,.02,-.36),(0,0,-.16)], .092, [1.05,.86,.9])
    ob.append(sphere(.155*k, P(0,0,-.03), g.m, (1.,.42,1.12)))
    D = [((-.115,0,.08),(-.165,-.02,.25),(-.185,-.075,.37),(-.165,-.125,.44)), ((-.040,0,.12),(-.055,-.01,.31),(-.060,-.06,.45),(-.045,-.115,.53)),
         ((.038,0,.12),(.055,-.02,.29),(.075,-.075,.41),(.070,-.135,.47)), ((.108,0,.07),(.150,-.03,.20),(.180,-.08,.30),(.178,-.13,.35)), ((-.11,-.01,-.08),(-.215,-.04,.01),(-.265,-.08,.11),(-.255,-.12,.19))]
    for d in D:
        fil(d, .036, [1.15,.95,.92,.62])
        for q in d[1:3]: ob.append(sphere(.039*k, P(*q), g.m))
    for d in D: q = Vector(d[3])-Vector(d[2]); ongles.append((P(*d[3]), q))
    for x, y in ((-.075,-.115),(-.025,-.125),(.028,-.120),(.075,-.10)): fil([(x*.7,-.055,-.10),(x,-.06,.03),(x*1.25,-.035,.12)], .013, None)
    bpy.context.view_layer.update(); 
    for p, q in ongles: pointe(Vector(p)+q.normalized()*.012, q, .075*k, .017*k, 'ONGLE', 8)
    return fondre(ob, g.m)

# ---------- structure commune ----------
def col():
    """Tete de cage sous le tonnerre et gros tuyau givre vers le canon du bas."""
    boite((CX,0,-.46), (.90,.58,.13), M['NOIR'], .03, nom='col'); boite((CX,0,-.545), (.74,.48,.06), M['ACIER'], .015, nom='joint')
    for x in (-.33,.33): boulon(CX+x, -.29, -.46, .038, L=.015)
    tuyau([(4.24,-.28,-.47),(4.44,-.44,-.45),(4.70,-.45,-.33),(4.86,-.24,-.20)], .058, 'CUGIVRE')
    for k in range(4): tore(.066, .012, M['LAITON'], (4.50+k*.045,-.447,-.425+k*.024), (0,-.55,0), 'bague')

def goutte(c, l, n, z, L=(.06,.24)):
    for _ in range(n):
        h = random.uniform(*L); tour([(0,.026),(h*.3,.017),(h*.7,.008),(h,.001)], GL['glacon'], (c+random.uniform(-l,l), random.uniform(-.16,.16), z), n=10, nom='glacon').rotation_euler = (0,pi/2,0)

# ---------- quatre propositions ----------
def glace_A():
    """Le pain nu : gros bloc brut pendu au croc, la pointe se voit dans la glace, cercle de chaine."""
    c = (CX,0,-1.10); t = (1.0,.62,1.16); taille_bloc(c, t, glace_vraie(voile=.75), 46, (.62,.90)); coeur((CX+.20,.08,-.96), (.34,.22,.52), .6); felures(c, t, 4)
    for x in (CX-.24, CX+.27):
        for s in (-1,1): boite((x,s*.295,-.72), (.075,.028,.44), M['NOIR'], .01, (s*.03,0,0), 'griffe'); pointe((x,s*.30,-.93), (0,-s*.8,-.45), .17, .036, 'NOIR'); boulon(x, s*.31, -.62, .026, L=.008)
    goutte(CX, .3, 9, -1.62); lampe((CX+.1,.16,-1.0), 9); lampe((CX,-.1,-1.95), 5)

def glace_B():
    """La main : cage ouverte en cornieres, une main de zombie prise dans le pain."""
    c = (CX,0,-1.09); t = (.80,.50,1.04); taille_bloc(c, t, glace_vraie(voile=.38, dens=.9), 20, (.86,.97)); main_morte((CX,-.02,-1.09), .92)
    coeur((CX+.02,.17,-1.08), (.52,.08,.74), 1.1, 60); felures((CX+.05,.10,-1.1), t, 3)
    boite((CX,0,-1.60), (.90,.58,.08), M['NOIR'], .02, nom='semelle')
    for sx in (-1,1):
        for sy in (-1,1):
            boite((CX+sx*.425,sy*.262,-1.06), (.030,.075,1.10), M['ACIER'], .008, nom='corniere'); boite((CX+sx*.395,sy*.288,-1.06), (.085,.026,1.10), M['ACIER'], .008, nom='corniere')
        for z in (-.66,-1.46): boulon(CX+sx*.395, -.301, z, .024, L=.006)
        for z in (-.92,-1.22): pointe((CX+sx*.45,-.10,z), (sx*.9,0,.35), .17, .042, 'POINTE')
    goutte(CX, .36, 12, -1.63); lampe((CX,.20,-1.0), 14); lampe((CX,-.1,-1.95), 5)

def glace_C():
    """Le tambour : un disque de glace dans une roue de fonte, comme un chargeur tambour."""
    z = -1.11; R = .50; g = glace_vraie(dens=1.0, voile=.4)
    tour([(-.20,R-.03),(-.17,R),(.17,R),(.20,R-.03)], g, (CX,0,z), 'Y', 72, 'disque de glace'); coeur((CX,.05,z), (.62,.16,.62), .7, 90); felures((CX,0,z), (.8,.3,.8), 4)
    for y in (-.215,.215): tour([(-.035,R+.045),(-.02,R+.065),(.02,R+.065),(.035,R+.045),(.035,R-.045),(-.035,R-.045)], M['NOIR'], (CX,y,z), 'Y', 72, 'jante', ferme=True)
    for k in range(8):
        a = 2*pi*k/8+.2; x, w = math.cos(a), math.sin(a); boite((CX+x*.31,-.235,z+w*.31), (.36,.035,.052), M['ACIER'], .012, (0,-a,0), 'rayon')
        boite((CX+x*(R+.045),0,z+w*(R+.045)), (.05,.40,.085), M['ACIER'], .012, (0,-a,0), 'entretoise'); boulon(CX+x*(R+.01), -.250, z+w*(R+.01), .024, L=.006)
    for k in range(24): a = 2*pi*k/24; boite((CX+(R+.058)*math.cos(a),-.215,z+(R+.058)*math.sin(a)), (.045,.055,.055), M['NOIR'], .008, (0,-a,0), 'cran')
    tour([(0,.15),(.05,.15),(.08,.12),(.12,.12),(.15,.08)], M['LAITON'], (CX,-.215,z), 'Y', 40, 'moyeu'); boulon(CX, -.36, z, .045, L=.02)
    goutte(CX, .22, 8, -1.62, (.05,.18)); lampe((CX,.17,z), 11); lampe((CX,-.1,-1.95), 5)

def glace_D():
    """L'eclatement : la glace a fait sauter la cage, des aiguilles sortent de partout."""
    c = Vector((CX,0,-.98)); g = glace_vraie('glace vive', voile=.35, dens=1.5, lueur=((CX,0,-.90), .50, .45))
    taille_bloc(c, (.80,.54,.80), g, 48, (.52,.86), 'noyau'); coeur(c, (.32,.20,.36), .7, 40)
    for a, i, L, r in ((-90,-.35,.92,.120),(-62,-.55,.88,.095),(-118,-.45,.80,.090),(-36,-.40,.74,.085),(-146,-.7,.56,.075),(-8,-.65,.62,.070),(-75,.5,.80,.10),(-105,.55,.74,.09),(-48,-1.1,.60,.07),(-100,-1.2,.62,.08),(-132,-1.3,.52,.065),(-20,-1.4,.46,.055),(-78,-.9,.70,.06),(-55,.9,.6,.07)):
        L *= random.uniform(.70,1.05); r *= random.uniform(.85,1.25); a = math.radians(a+random.uniform(-15,15)); d = Vector((math.cos(a), i*.75, math.sin(a))); cristal(c+Vector((d.x*.12, d.y*.08, d.z*.12)), d, L, r, g)
    for sx, sy, k in ((-1,-1,-.10),(1,-1,.34),(1,1,.2),(-1,1,-.1)):
        x = CX+sx*.40; y = sy*.25; o = forge_plat([(x,y,-.52),(x+sx*.02,y,-.74),(x+k,y+sy*.05,-.95),(x+k*2.0,y+sy*.10,-1.05)], .07, .026)
    boite((CX-.02,-.285,-.70), (.86,.022,.06), M['ACIER'], .008, (0,.10,0), 'barreau tordu')
    for x, z, a in ((4.70,-1.55,.1),(4.77,-1.36,.5),(4.52,-1.73,-.5),(4.80,-1.12,.6)): cristal((x,-.02,z), (.8,-.6,a), random.uniform(.24,.36), .045, g)
    lampe(c+Vector((0,.14,0)), 5); lampe((CX,-.2,-2.0), 6)

def forge_plat(pts, w, e):
    """Fer plat tordu."""
    cu = cable(pts, .5, M['ACIER'], nom='fer tordu', res=8); d = cu.data; d.bevel_depth = 0; d.extrude = w/2
    m = cu.modifiers.new('e','SOLIDIFY'); m.thickness = e; m.offset = 0; return cu

def glace_E():
    """Choix retenu (B + C) : la main de zombie prise dans le tambour ; une main et des griffes courtes de chaque cote."""
    z = -1.11; R = .52; g = glace_vraie(dens=.9, voile=.42)
    tour([(-.20,R-.04),(-.17,R),(.17,R),(.20,R-.04)], g, (CX,0,z), 'Y', 72, 'disque de glace'); h = main_morte((CX+.01,-.080,z+.02), .82)      # une main contre chaque vitre : le joueur voit le cote gauche
    d = h.copy(); bpy.context.scene.collection.objects.link(d); d.matrix_world = Matrix.Diagonal((1,-1,1,1))
    coeur((CX,0,z), (.66,.035,.66), .9, 60); felures((CX+.05,.04,z), (.8,.3,.8), 3)
    for y in (-.215,.215): tour([(-.035,R+.045),(-.02,R+.065),(.02,R+.065),(.035,R+.045),(.035,R-.045),(-.035,R-.045)], M['NOIR'], (CX,y,z), 'Y', 72, 'jante', ferme=True)
    for k in range(8):
        a = 2*pi*k/8+.2; x, w = math.cos(a), math.sin(a)
        boite((CX+x*(R+.045),0,z+w*(R+.045)), (.05,.40,.085), M['ACIER'], .012, (0,-a,0), 'entretoise')
        for s in (-1,1): boite((CX+x*(R-.01),s*.258,z+w*(R-.01)), (.15,.030,.085), M['ACIER'], .012, (0,-a,0), 'griffe'); pointe((CX+x*(R-.08),s*.258,z+w*(R-.08)), (-x,-s*.22,-w), .115, .040, 'ACIER'); boulon(CX+x*(R+.01), s*.270, z+w*(R+.01), .026, L=.006)
    for k in range(48): a = 2*pi*k/24; boite((CX+(R+.058)*math.cos(a),-.215 if k < 24 else .215,z+(R+.058)*math.sin(a)), (.045,.055,.055), M['NOIR'], .008, (0,-a,0), 'cran')
    goutte(CX, .22, 9, -1.65, (.05,.20)); lampe((CX,0,z+.05), 14); lampe((CX,-.1,-1.95), 5)

GL = {}
GLACES = dict(E=glace_E, A=glace_A, B=glace_B, C=glace_C, D=glace_D)
def poser(k):
    M['LAITON']; GL['glacon'] = glace_vraie('glacon', dens=.6, voile=.6); col(); GLACES[k]()
