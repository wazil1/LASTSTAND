# Quatre noyaux avec leurs anneaux, a poser au centre de la roue (rayon interieur de la jante : 1.04).
from gyro import *
from mathutils import noise
VC = (.40,-.89,.18)          # direction de la camera, pour le halo du trou noir

def eclat(nom, col, f):
    g = G(nom); g.p.inputs['Base Color'].default_value = (0,0,0,1); g.p.inputs['Emission Color'].default_value = (*col,1); g.p.inputs['Emission Strength'].default_value = f; return g.m
def lueur(c, e, r, col=(.35,.12,1)):
    l = bpy.data.lights.new('lueur','POINT'); l.energy = e; l.color = col; l.shadow_soft_size = r; o = bpy.data.objects.new('lueur', l); bpy.context.scene.collection.objects.link(o); o.location = c; return o
def sans_ombre(o): o.visible_shadow = False; return o
def bouts(rd): t = rd.uniform(0,2*pi); z = rd.uniform(-1,1); q = math.sqrt(1-z*z); return Vector((q*math.cos(t), q*math.sin(t), z))
def poussiere(c, r0, r1, n, mats_, ta=(.012,.05), g=5, plat=1.):
    rd = random.Random(g)
    for k in range(n): d = bouts(rd); d.y *= plat; p = Vector(c)+d.normalized()*rd.uniform(r0,r1); boite(p, tuple(rd.uniform(*ta) for _ in range(3)), M[rd.choice(mats_)], .003, tuple(rd.uniform(0,3) for _ in range(3)), 'debris')

def orbe(c):
    """A. Masse noire dechiree, coeur blanc violet qui perce par les trous, crocs d'acier tournes vers l'interieur."""
    c = Vector(c); r = .36; cardan(c, 1.04, r, e=.15, w=.16, noy=lambda *a: None, pointes=False, f=-R90+.62, b=.62)
    M['BLANCV'] = eclat('coeur violet', (.20,.03,1), 6); sans_ombre(sphere(r*.80, c, M['BLANCV'])); M['PUR'] = eclat('coeur blanc', (.60,.32,1), 14); sans_ombre(sphere(.085, c+Vector(VC)*r*.74, M['PUR'], (1.5,.5,1))); M['ENCRE'] = simple('encre', (.006,.004,.010), .38)
    for ra, am, th, s in ((1.0,.13,.13,0),(1.17,.20,-.03,7)):
        bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=6, radius=1); mort = []
        for v in bm.verts: n = noise.fractal(v.co*1.9+Vector((s,3,1)), 1.3, 2., 4); v.co = v.co*r*(ra+am*n)
        for f in bm.faces:
            q = f.calc_center_median().normalized()
            if noise.fractal(q*1.7+Vector((9,s,4)), 1.05, 2.1, 5) > th: mort.append(f)
        bmesh.ops.delete(bm, geom=mort, context='FACES'); o = depuis_bm(bm, 'encre', M['ENCRE']); o.location = c; sans_ombre(o); m = o.modifiers.new('s','SOLIDIFY'); m.thickness = .022
    rd = random.Random(12)
    for k in range(34):
        d = bouts(rd); a = d.cross(Vector((.3,.2,1))).normalized(); L = rd.uniform(.10,.30); p = c+d*r*1.05; cable([p, p+d*L*.5+a*L*.18, p+d*L+a*L*.6], rd.uniform(.012,.028), M['ENCRE'], [1,.6,.04], 'filament', res=6)
    N = Matrix.Rotation(-R90+.62,4,'Z'); u = Vector((-math.sin(-R90+.62),math.cos(-R90+.62),0)); K = Matrix.Rotation(.62,4,u) @ N
    for k in range(8): t = 2*pi*k/8+.2; d = K.to_3x3() @ Vector((0,math.cos(t),math.sin(t))); a = c+d*.655; tige(a, a-d*.17, .042, 'VIF', 5, .003); tige(a+d*.02, a-d*.02, .06, 'NOIR', 6)
    poussiere(c, .50, .60, 12, ('ENCRE',)); lueur(c, 70, .2)

def accretion(c, r, rot=(.36,.22,0), NA=360, NR=44, f=6, nom='accretion'):
    """Disque d'accretion en spirale : couleurs peintes sur les sommets."""
    bm = bmesh.new(); co = bm.loops.layers.float_color.new('Col'); V = []; C = []
    for i in range(NR):
        q = i/(NR-1); R = r*(1.22+1.05*q); V.append([]); C.append([])
        for k in range(NA):
            a = 2*pi*k/NA; w = a+2.6*math.log(1.2+q*2.2); n = .5+.5*noise.fractal(Vector((math.cos(w)*2.2, math.sin(w)*2.2, q*7)), .8, 2.1, 5); n2 = .5+.5*math.sin(w*5+n*5)
            I = max(0,(1-q)**1.1*(.35+1.1*n)*(.55+.6*n2)); al = min(1, I*2.0)*min(1,(1-q)*5); h = max(0,1-q*2.6); j = I*1.5
            C[-1].append(((.24+.75*h)*j, (.05+.52*h)*j, (1.0)*j, al)); V[-1].append(bm.verts.new((R*math.cos(a), R*math.sin(a), .048*r*math.sin(w*3)*q)))
    for i in range(NR-1):
        for k in range(NA):
            fa = bm.faces.new((V[i][k],V[i][(k+1)%NA],V[i+1][(k+1)%NA],V[i+1][k])); ids = ((i,k),(i,(k+1)%NA),(i+1,(k+1)%NA),(i+1,k))
            for l, (x, y) in zip(fa.loops, ids): l[co] = C[x][y]
    g = G(nom); at = g.n('ShaderNodeVertexColor'); at.layer_name = 'Col'; g.p.inputs['Base Color'].default_value = (0,0,0,1); g.l(at.outputs['Color'], g.p.inputs['Emission Color']); g.l(at.outputs['Alpha'], g.p.inputs['Alpha']); g.p.inputs['Emission Strength'].default_value = f
    o = depuis_bm(bm, 'accretion', g.m); o.location = c; o.rotation_euler = rot; sans_ombre(o)

def trou_noir(c):
    """B. Sphere de noir absolu, disque d'accretion en spirale, deux larges bandes gravees."""
    c = Vector(c); r = .25; f, b = -R90+.62, .42; cardan(c, 1.04, r, e=.15, w=.16, noy=lambda *a: None, pointes=False, f=f, b=b, l2=(.05,.12), l3=(.045,.075))
    g = G('neant'); g.p.inputs['Base Color'].default_value = (0,0,0,1); g.p.inputs['Roughness'].default_value = 1; g.p.inputs['Specular IOR Level'].default_value = 0; sans_ombre(sphere(r, c, g.m))
    accretion(c, r)
    ha = eclat('halo', (.62,.35,1), 6); qv = Vector(VC).to_track_quat('X','Z')
    for R_, e in ((r*1.10,.010),(r*1.17,.004)): o = tore(R_, e, ha, c); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = qv; sans_ombre(o)
    M['BRAISE'] = eclat('braise', (1,.32,.06), 9); rd = random.Random(4)
    for k in range(16): a = rd.uniform(0,2*pi); q = rd.uniform(.34,.56); p = Matrix.Rotation(.22,3,'Y') @ Matrix.Rotation(.36,3,'X') @ Vector((q*math.cos(a),q*math.sin(a),rd.uniform(-.03,.03))); sphere(rd.uniform(.004,.010), c+p, M['BRAISE'])
    N = Matrix.Rotation(f,4,'Z'); u = Vector((-math.sin(f),math.cos(f),0)); K = Matrix.Rotation(b,4,u) @ N
    for m, R_, n, w in ((N,.835,48,.12),(K,.665,40,.10)):          # gravures de repere sur le chant des bandes
        for k in range(n):
            o = boite((0,0,0), (w*(1.4 if k%4==0 else .8)*(.7 if R_<.7 else 1),.012,.05 if k%4==0 else .02), M['VIDE'], .002, nom='gravure'); o.matrix_world = Matrix.Translation(c) @ m @ Matrix.Rotation(2*pi*k/n,4,'X') @ Matrix.Translation((0,R_+.026,0))
    poussiere(c, .42, .56, 14, ('OBS','VIF'), plat=.4); lueur(c+Vector((.05,-.32,.18)), 26, .2); lueur(c+Vector((0,.3,-.2)), 26, .2)

def cristal(c):
    """C. Bloc de cristal brut serre dans quatre crocs forges, fendu, qui perd ses eclats."""
    c = Vector(c); f, b = -R90+.62, .5; cardan(c, 1.04, .3, e=.15, w=.16, noy=lambda *a: None, pointes=False, f=f, b=b, l2=(.10,.075), l3=(.09,.06))
    g = G('cristal'); s = g.n('ShaderNodeVectorMath', operation='DISTANCE'); g.l(g.pos.outputs['Position'], s.inputs[0]); s.inputs[1].default_value = c; d = g.rampe(s.outputs['Value'], .03, .30, 1, 0); n = g.bruit(9,8,.7)
    co = g.mel(d, (.030,.003,.075), (.25,.04,.9)); g.l(co, g.p.inputs['Base Color']); g.l(g.mel(d, (.10,.008,.42), (.38,.10,1)), g.p.inputs['Emission Color']); g.l(g.op('MULTIPLY', g.op('POWER', d, 2.2), 1.), g.p.inputs['Emission Strength'])
    f_ = g.n('ShaderNodeMath', operation='MULTIPLY_ADD'); g.l(g.op('POWER', d, 2.4), f_.inputs[0]); f_.inputs[1].default_value = 4; f_.inputs[2].default_value = .035; g.l(f_.outputs[0], g.p.inputs['Emission Strength'])
    g.l(g.rampe(n,.35,.7,.04,.28), g.p.inputs['Roughness']); g.p.inputs['Transmission Weight'].default_value = .35; g.p.inputs['IOR'].default_value = 1.55; g.p.inputs['Coat Weight'].default_value = .6; M['CRISTAL'] = g.m
    def prisme(p, d, L, w):
        o = tour([(-L*.12,w*.7),(0,w),(L*.68,w*.92),(L*.86,w*.52),(L,w*.05)], M['CRISTAL'], p, n=6, nom='cristal'); o.data.shade_flat(); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(d).to_track_quat('X','Z') @ Vector((1,0,0)).rotation_difference(Vector((1,0,0))); sans_ombre(o)
    rd = random.Random(21); A = Vector((.35,-.15,1)).normalized()
    for s_, L, w in ((1,.60,.105),(-1,.44,.115)): prisme(c, A*s_, L, w)
    for k in range(22):
        d_ = bouts(rd); d_ = (d_+A*rd.choice((-.3,.5,.9))).normalized(); prisme(c+d_*.03, d_, rd.uniform(.24,.56), rd.uniform(.030,.066))
    for k in range(13): d_ = bouts(rd); prisme(c+d_*rd.uniform(.46,.62), bouts(rd), rd.uniform(.05,.12), rd.uniform(.012,.028))
    N = Matrix.Rotation(f,4,'Z'); u = Vector((-math.sin(f),math.cos(f),0)); K = (Matrix.Rotation(b,4,u) @ N).to_3x3(); nn = K @ Vector((1,0,0))
    for k in range(4):
        t = pi/4+k*R90; d_ = K @ Vector((0,math.cos(t),math.sin(t))); s_ = 1 if k%2 else -1; p = c+d_*.64
        cable([p, p-d_*.10+nn*s_*.12, p-d_*.28+nn*s_*.13, p-d_*.42+nn*s_*.03], .052, M['FORGE'], [1.25,1,.8,.06], 'croc', res=10); tige(p+d_*.03, p-d_*.05, .075, 'NOIR', 6)
    lueur(c, 60, .25)

def rotor(c):
    """D. La vraie masse d'un gyroscope : deux demi coques de fonte que la gravite n'arrive plus a refermer."""
    c = Vector(c); f, b = -R90+.50, .50; r = .43; cardan(c, 1.04, r, e=.15, w=.16, noy=lambda *a: None, f=f, b=b, l2=(.075,.075), l3=(.06,.06))
    N = Matrix.Rotation(f,4,'Z'); u = Vector((-math.sin(f),math.cos(f),0)); v = (Matrix.Rotation(b,3,u) @ Vector((0,0,1))).normalized(); M['BLANCV'] = eclat('coeur blanc', (.42,.14,1), 9); M['FENTE'] = eclat('fente', (.22,.03,1), 5)
    for s in (1,-1):
        w = v*s; q = w.to_track_quat('X','Z')
        def P(prof, mat, n=72, nom='coque'): o = tour(prof, M[mat], c, n=n, nom=nom); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = q; return o
        g_ = .055; P([(g_,r*.35),(g_,r*.97),(g_+.02,r),(g_+.085,r),(g_+.10,r*.955)]+[(g_+.10+(r*.80)*math.sin(a),r*.955*math.cos(a)) for a in [k*pi/2/12 for k in range(1,11)]]+[(g_+.10+r*.82,.05)], 'NOIR'); P([(g_+.012,r*.985),(g_+.02,r*1.03),(g_+.07,r*1.03),(g_+.078,r*.985)], 'BRONZE', nom='bandage')
        X = q @ Vector((0,1,0)); Y = q @ Vector((0,0,1))
        for k in range(12):
            t = 2*pi*k/12; d = X*math.cos(t)+Y*math.sin(t); pr = [c+w*(g_+.10+r*.80*math.sin(a))+d*r*.965*math.cos(a) for a in (.10,.5,.9,1.2)]; cable(pr, .016, M['FORGE'], nom='nervure', res=8)
            t += pi/12; d = X*math.cos(t)+Y*math.sin(t); a = .45; p = c+w*(g_+.10+r*.80*math.sin(a))+d*r*.955*math.cos(a); a2 = .80; p2 = c+w*(g_+.10+r*.80*math.sin(a2))+d*r*.955*math.cos(a2); sans_ombre(tige(p, p2, .013, 'FENTE', 10, .006, 'fente'))
            tige(c+w*(g_+.02)+d*r*.88, c+w*(g_-.012)+d*r*.88, .020, 'VIF', 6)
    o = tour([(-.022,r*.86),(.022,r*.86)], M['BLANCV'], c, n=64, nom='faille'); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = v.to_track_quat('X','Z'); sans_ombre(o)
    X = v.to_track_quat('X','Z') @ Vector((0,1,0)); Y = v.cross(X); rd = random.Random(6)
    for k in range(14): t = rd.uniform(0,2*pi); d = X*math.cos(t)+Y*math.sin(t); p = c+d*r*rd.uniform(1.08,1.30)+v*rd.uniform(-.05,.05); boite(p, tuple(rd.uniform(.012,.045) for _ in range(3)), M[rd.choice(('OBS','VIF','FORGE'))], .003, (k,t,1))
    for k in range(4):          # bobinages de cuivre sur le deuxieme anneau
        for j in range(9): t = pi/4+k*R90+(j-4)*.036; d = Vector((0,math.cos(t),math.sin(t))); o = tore(.072, .013, M['CUIVRE'], (0,0,0), nom='spire'); o.matrix_world = Matrix.Translation(c+N.to_3x3() @ d*.835) @ N @ Matrix.Rotation(t,4,'X') @ Matrix.Rotation(R90,4,'Y')
    lueur(c+Vector((.1,-.55,.05)), 16, .15); lueur(c+Vector((0,.5,0)), 20, .15)
