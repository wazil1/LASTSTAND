# Quatre coeurs a loger dans les barres de la coulee. Tous naissent larges sur la jante (x=4.05) et finissent dans la cage des griffes.
# Place libre : rayon .45 de x=4.1 a 5.0, .36 vers x=5.6, puis environ .55 dans la cage jusqu'a x=6.4.
import os, sys; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'outils'))
from gyro import *
from coeurs import eclat, lueur, sans_ombre, bouts
from corps import pol
from bouches import ZB
from mathutils import noise
import plugins as pl
AX = (0,0,ZB)

def socle(r=.36, mat='SARCELLE'):
    """Bride large, boulonnee sur la jante : la mecanique sort de la roue sans goulot."""
    tour([(3.88,.34),(3.96,.46),(4.06,.51),(4.17,.51),(4.21,.47),(4.21,r),(4.10,r-.02)], M[mat], AX, n=72, nom='bride')
    for k in range(14): p = pol(4.19,.455,2*pi*k/14+.1); tige(p, p+Vector((.045,0,0)), .026, 'VIF', 6)
    jante(.515, .03, .03, 'LAITON', (4.10,0,ZB))

def aubes(x, r0, r1, n, corde, mat, ep=.012, vr=(.45,1.05), a0=0):
    """Etage de turbine : pales vrillees du moyeu vers le bout."""
    bm = bmesh.new()
    for k in range(n):
        a = 2*pi*k/n+a0; e = Vector((0,math.cos(a),math.sin(a))); t = Vector((0,-math.sin(a),math.cos(a))); L = []
        for i in range(6):
            s = i/5; v = vr[0]+(vr[1]-vr[0])*s; c = corde*(1-.18*s); d = Vector((math.cos(v),0,0))+t*math.sin(v); no = Vector((-math.sin(v),0,0))+t*math.cos(v); p = Vector((x,0,ZB))+e*(r0+(r1-r0)*s)
            L.append([bm.verts.new(p+d*c*u+no*c*(.16-.64*u*u)) for u in (-.5,-.25,0,.25,.5)])
        for A, B in zip(L, L[1:]): [bm.faces.new((A[j],A[j+1],B[j+1],B[j])) for j in range(4)]
    o = depuis_bm(bm, 'aubes', M[mat]); m = o.modifiers.new('s','SOLIDIFY'); m.thickness = ep; m.offset = 0; return o

def turbine():
    """A. Compresseur de reacteur : cinq etages de pales qui se resserrent, une soufflante dans les griffes."""
    M['PALE'] = simple('pale polie', (.60,.60,.62), .24, 1.0)
    for x, e in ((4.48,7),(4.72,6),(5.02,5),(5.26,5),(6.25,5)): lampe((x,-.50,ZB+.12), e, .10, (.80,.72,1)); lampe((x-.02,0,ZB+.30), 3, .05)
    socle(.40, 'NOIR'); tour([(4.10,.20),(4.90,.17),(5.55,.13),(5.80,.11),(6.0,.11)], M['FORGE'], AX)
    for i, (x, r) in enumerate(((4.36,.440),(4.60,.425),(4.84,.405),(5.14,.380),(5.38,.355))):
        aubes(x, .12, r, 26-2*i, .150-.012*i, 'PALE' if i%2 == 0 else 'LAITON', a0=i*.1)
        if i not in (2,4): jante(r+.006, .035, .018, 'LAITON', (x+.12,0,ZB)); aubes(x+.12, .12, r, 14, .05, 'NOIR', .016, (-.3,-.4))
    pl.roulement((5.62,0,ZB), (1,0,0), .375, .12, .09, M['VIF'])
    aubes(5.98, .12, .50, 9, .30, 'BRONZE', .020, (.40,1.10)); tour([(5.84,.12),(5.90,.17),(6.06,.17),(6.18,.15),(6.34,.095),(6.44,.04),(6.47,.005)], M['NOIR'], AX, n=64, nom='ogive')
    R = lambda x: .172 if x < 6.06 else max(.004,.172*(1-((x-6.06)/.41)**1.9)); M['TRAIT'] = simple('trait creme', (.62,.55,.38), .45)
    cable([pol(6.07+.375*t, R(6.07+.375*t), 1.2+7.5*t)-Vector((0,0,.07-ZB)) for t in [k/34 for k in range(35)]], .011, M['TRAIT'], [1.3-1.0*k/34 for k in range(35)], 'spirale', res=5)

def lampe(c, e, r, col=(.35,.12,1)):
    """Lumiere invisible a l'oeil, meme a travers le verre."""
    o = lueur(c, e, r, col); o.visible_camera = o.visible_transmission = o.visible_glossy = False
def courant(x0, x1, Rf, vis_, force, g=0, dens=1., NX=170, NA=150, cz=ZB, blanc=.6):
    """Nappe de matiere en spirale, peinte comme le disque du trou noir : filaments, trous, bords dechires."""
    bm = bmesh.new(); co = bm.loops.layers.float_color.new('Col'); V = []; C = []
    for i in range(NX):
        t = i/(NX-1); x = x0+(x1-x0)*t; V.append([]); C.append([])
        for k in range(NA):
            a = 2*pi*k/NA; w = a-vis_*2*pi*t; n = .5+.5*noise.fractal(Vector((math.cos(w)*1.5+g, math.sin(w)*1.5, t*2.2+g)), .75, 2.1, 6); fi = .5+.5*math.sin(w*4+n*9+g)
            I = max(0, n*1.35-.42)*(.35+.9*fi**2)*dens; al = min(1,I*2.1)*min(1,t*14,(1-t)*14); h = max(0, I-.42)*2*blanc; R = Rf(x)*(.90+.16*n)
            C[-1].append(((.20+.70*h)*I*1.7, (.035+.55*h)*I*1.7, 1.0*I*1.7, al)); V[-1].append(bm.verts.new((x, R*math.cos(a), cz+R*math.sin(a))))
    for i in range(NX-1):
        for k in range(NA):
            j = (k+1)%NA; fa = bm.faces.new((V[i][k],V[i][j],V[i+1][j],V[i+1][k]))
            for l, (p, q) in zip(fa.loops, ((i,k),(i,j),(i+1,j),(i+1,k))): l[co] = C[p][q]
    m = G('courant %g' % g); at = m.n('ShaderNodeVertexColor'); at.layer_name = 'Col'; m.p.inputs['Base Color'].default_value = (0,0,0,1); m.l(at.outputs['Color'], m.p.inputs['Emission Color']); m.l(at.outputs['Alpha'], m.p.inputs['Alpha']); m.p.inputs['Emission Strength'].default_value = force; m.p.inputs['Specular IOR Level'].default_value = 0
    sans_ombre(depuis_bm(bm, 'courant', m.m))
def flux(x0, x1, Rf, n, tours, r, mat, g=1, amp=.12, a0=0, fin=None):
    rd = random.Random(g)
    for k in range(n):
        q = rd.uniform(.55,1.); ph = 2*pi*k/n+a0; P = []; E = []
        for i in range(25):
            t = i/24; x = x0+(x1-x0)*t; R = Rf(x)*q*(1+amp*math.sin(t*9+k*2)); P.append((x, R*math.cos(ph+tours*2*pi*t), ZB+R*math.sin(ph+tours*2*pi*t))); E.append(rd.uniform(.6,1.35)*(1 if fin is None else (1-t)**fin+.05))
        sans_ombre(cable(P, r, mat, E, 'flux', res=6))

def tube():
    """B. Tube de verre : la matiere arrachee au trou noir traverse l'arme et ressort entre les griffes."""
    socle(.40); V_, W_ = eclat('flux violet', (.24,.05,1), 3.2), eclat('flux blanc', (.55,.32,1), 7)
    def Rv(x): return .40-.205*max(0,min(1,(x-4.40)/1.25))**1.15
    tour([(x,Rv(x)) for x in [4.14+k*1.60/20 for k in range(21)]], M['VERRE'], AX, n=72, nom='verre').visible_shadow = False
    tour([(3.56,.13),(3.62,.19),(3.70,.16),(3.84,.16)], M['LAITON'], (0,0,.10)); sans_ombre(tour([(3.55,.105),(3.60,.105)], W_, (0,0,.10)))
    courant(3.02, 3.60, lambda x: .085+.11*((3.60-x)/.58)**1.6, .9, 5, 3, 1.25, 70, 90, .10)          # aspire depuis le disque
    courant(4.15, 5.76, lambda x: Rv(x)*.86, 1.5, 3.2, 1); courant(4.15, 5.78, lambda x: Rv(x)*.58, 2.1, 4.5, 5); courant(4.15, 5.80, lambda x: Rv(x)*.26, 2.8, 7, 9, 1.5, blanc=1)
    rd = random.Random(8)
    for k in range(26): x = rd.uniform(4.25,5.6); a = rd.uniform(0,2*pi); r = Rv(x)*rd.uniform(.3,.8); s = rd.uniform(.02,.06); boite((x,r*math.cos(a),ZB+r*math.sin(a)), (s*1.6,s,s*.8), M['OBS'], .003, (a,k,1), 'debris')
    for x, e in ((4.24,.07),(4.70,.045),(5.20,.045),(5.70,.07)):
        R = Rv(x); tour([(-e,R+.004),(-e+.015,R+.035),(e-.015,R+.035),(e,R+.004)], M['LAITON'], (x,0,ZB), n=64, nom='bague'); [tige(pol(x,R+.02,2*pi*k/8), pol(x,R+.055,2*pi*k/8), .016, 'VIF', 6) for k in range(8)]
    for k in range(6): a = 2*pi*k/6; cable([pol(x,Rv(x)+.03,a)-Vector((0,0,.07-ZB)) for x in (4.24,4.70,5.20,5.70)], .013, M['NOIR'], nom='tirant')
    tour([(5.74,.215),(5.80,.235),(5.92,.20),(6.04,.24),(6.14,.31),(6.16,.30),(6.05,.21),(5.95,.16)], M['CUIVRE'], AX, n=64, nom='buse')
    for q, vt, fo, g_ in ((1,1.2,3.2,12),(.5,1.8,6,15)): courant(5.98, 7.38, lambda x: q*(.19*(1-(x-5.98)/1.40)**1.3+.014), vt, fo, g_, 1.25, 130, 80)
    for x, e in ((4.45,9),(5.1,7),(6.35,9)): lampe((x,-.30,ZB+.10), e, .12)

def fente():
    """Interieur des fissures : violet brulant pres de l'axe, eteint pres de la surface."""
    g = G('fente'); m = g.n('ShaderNodeVectorMath', operation='MULTIPLY_ADD'); g.l(g.pos.outputs['Position'], m.inputs[0]); m.inputs[1].default_value = (0,1,1); m.inputs[2].default_value = (0,0,-ZB); s = g.n('ShaderNodeVectorMath', operation='LENGTH'); g.l(m.outputs[0], s.inputs[0])
    d = g.rampe(s.outputs['Value'], .10, .33, 1, .10); g.p.inputs['Base Color'].default_value = (.01,.004,.03,1); g.p.inputs['Emission Color'].default_value = (.17,.022,1,1); g.l(g.op('MULTIPLY', d, 2.4), g.p.inputs['Emission Strength']); return g.m
def fuseau():
    """C. Un eclat de pierre noire fendu, qui flotte entre les barres sans rien toucher."""
    socle(.40, 'NOIR'); rd = random.Random(17); n = 13; prof = [(4.36,.05),(4.44,.17),(4.56,.27),(4.72,.335),(4.92,.355),(5.12,.335),(5.34,.30),(5.58,.245),(5.84,.20),(6.10,.150),(6.36,.100),(6.58,.055),(6.80,.010)]; bm = bmesh.new(); an = []
    for i, (x, r) in enumerate(prof): an.append([bm.verts.new((x+rd.uniform(-.05,.05)*(0<i<12), r*rd.uniform(.80,1.08)*math.cos(2*pi*k/n+i*.22), ZB+r*rd.uniform(.80,1.08)*math.sin(2*pi*k/n+i*.22))) for k in range(n)])
    for A, B in zip(an, an[1:]):
        for k in range(n): a, b, c, d = A[k],A[(k+1)%n],B[(k+1)%n],B[k]; bm.faces.new((a,b,c)); bm.faces.new((a,c,d))
    bm.faces.new(an[0]); bm.faces.new(an[-1])
    g = G('pierre noire'); g.p.inputs['Base Color'].default_value = (.016,.013,.022,1); g.l(g.rampe(g.bruit(14,6,.7),.35,.7,.12,.42), g.p.inputs['Roughness']); g.p.inputs['Coat Weight'].default_value = .5; M['PIERREN'] = g.m
    o = depuis_bm(bm, 'fuseau', M['PIERREN']); E = pl.casser(o, 34, .5, .007, .055, fente(), 5)
    for e in E: e.data.shade_flat(); e.rotation_euler = tuple(rd.uniform(-.035,.035) for _ in range(3)); e.visible_shadow = False
    for k in range(34): d = bouts(rd); x = rd.uniform(4.4,6.5); r = rd.uniform(.36,.44) if x < 5.6 else rd.uniform(.22,.48); s = rd.uniform(.012,.045); boite((x,r*d.y,ZB+r*d.z), (s*1.8,s,s*.7), M['PIERREN'], .002, (k,d.x*3,1), 'debris')
    M['ANNEAU'] = eclat('anneau', (.17,.022,1), 1.6); sans_ombre(jante(.33, .022, .010, 'ANNEAU', (4.225,0,ZB))); tour([(4.12,.30),(4.24,.30),(4.20,.10)], M['BRONZE'], AX, n=64)
    for k in range(3):
        a = 2*pi*k/3+pi; tige(pol(4.20,.39,a), pol(4.34,.39,a), .045, 'BRONZE', 16, .032); pointe(pol(4.33,.39,a), (1,-.55*math.cos(a),-.55*math.sin(a)), .20, .030, 'VIF', 6)
    for x, e in ((4.7,5),(5.5,4),(6.2,4)): lampe((x,-.46,ZB+.20), e, .10, (.55,.42,1))

def transmission():
    """D. Boite de vitesses a nu : trains d'engrenages, gros ressort, foret de laiton entre les griffes."""
    socle(.40); X = (1,0,0); tige((4.1,0,ZB),(5.75,0,ZB), .065, 'VIF')
    for x, r, n in ((4.38,.225,20),(4.59,.180,16),(4.80,.140,13)): pl.engrenage((x,0,ZB), X, r, n, .13, .06, M['LAITON'], .25)
    for a in (pi-1.0, pi+1.0, 0):
        q = pol(0,.300,a)-Vector((0,0,.07-ZB)); tige(q+Vector((4.2,0,0)), q+Vector((4.96,0,0)), .032, 'VIF')
        for x, r, n in ((4.38,.080,8),(4.59,.122,11),(4.80,.160,14)): pl.engrenage(q+Vector((x,0,0)), X, r, n, .13, .03, M['VIF' if n != 11 else 'BRONZE'], -.25)
        tour([(4.96,.075),(5.02,.075),(5.04,.055)], M['LAITON'], (0,q.y,q.z), n=24)
    tour([(4.92,.06),(4.92,.43),(4.94,.45),(5.02,.45),(5.04,.43),(5.04,.06)], M['SARCELLE'], AX, n=72, nom='flasque')
    for k in range(3): a = 2*pi*k/3+pi; tige(pol(4.2,.415,a), pol(4.93,.415,a), .026, 'FORGE')
    pl.ressort_vrai((5.06,0,ZB), X, .265, .50, 6, .034, M['VIF']); tour([(5.04,.15),(5.55,.13)], M['NOIR'], AX)
    pl.roulement((5.62,0,ZB), X, .375, .10, .09, M['VIF'])
    R = lambda t: .235*(1-t)**.75+.012; tour([(5.68+.80*t, R(t)*.72) for t in [k/16 for k in range(17)]], M['LAITON'], AX, n=48, nom='foret')
    for s in (0,pi): cable([pol(5.70+.77*t, R(t)*.80, s+11*t)-Vector((0,0,.07-ZB)) for t in [k/40 for k in range(41)]], .050, M['LAITON'], [max(.12,(1-k/40)**.7) for k in range(41)], 'filet', res=5)
