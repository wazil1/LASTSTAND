# Arme a une main, d'apres le pistolet laser de Black Ops 2 : la roue est le tambour, une seule grosse poignee dessous, rien d'autre a tenir.
# Echelle : la poignee fait environ 2 unites, soit une paume ; l'arme entiere en fait 6.
import os, sys; sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'outils'))
from gyro import *
from gyro import _face
from liaisons import balaye
from crosses import rond, rosette, lacage
import plugins as pl

def bord(a, r): a = math.radians(a); return Vector((2.75+r*math.cos(a), 0, .10+r*math.sin(a)))
def le_long(prof, mat, a, d, n=48, nom='piece'):
    o = tour(prof, M[mat], a, n=n, nom=nom); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector(d).to_track_quat('X','Z'); return o
def verin(a, b, r=.13, part=.52):
    """Verin a ressort entre deux points : corps bleu canard, ecrou de laiton, tige polie, ressort de cuivre."""
    a, b = Vector(a), Vector(b); L = (b-a).length; d = (b-a)/L; c = L*part
    le_long([(0,r*.8),(.02,r*1.2),(.10,r*1.2),(.12,r),(c-.10,r),(c-.08,r*1.16),(c-.02,r*1.16),(c,r*.8)], 'SARCELLE', a, d, nom='verin'); le_long([(c-.01,r*.6),(c,r*.95),(c+.07,r*.95),(c+.07,r*.6)], 'LAITON', a, d, 6)
    tige(a+d*c, b, r*.42, 'VIF'); pl.ressort_vrai(a+d*(c+.08), d, r*.82, L-c-.13, max(4,int((L-c)/.075)), r*.16, M['CUIVRE']); le_long([(L-.05,r*.7),(L-.04,r*1.15),(L+.03,r*1.15),(L+.04,r*.7)], 'NOIR', a, d)
def prise(m, mat='BAKE', stries=0, dessus=0):
    """Grosse poignee : armature d'acier, plaquettes epaisses, vis. m = ligne centrale (x, z, demi-largeur)."""
    C = [Vector((a,b,h)) for a, b, h in courbe(m, 6)]; av = []; ar = []; pv = []; pr = []
    for i, p in enumerate(C):
        t = C[min(i+1,len(C)-1)]-C[max(0,i-1)]; t = Vector((t.x,t.y)).normalized(); n = Vector((-t.y,t.x)); q = Vector((p.x,p.y)); av.append(tuple(q+n*p.z)); ar.append(tuple(q-n*p.z)); pv.append(tuple(q+n*(p.z-.055))); pr.append(tuple(q-n*(p.z-.055)))
    profil(av+ar[::-1], .36, M['FORGE'], 'armature', bev=.045, seg=4); i0 = dessus or 4; e = len(C)-3
    for s in (-1,1): profil(pv[i0:e]+pr[i0:e][::-1], .16, M[mat], 'plaquette', y=s*.225, bev=.065, seg=6)
    for k in range(stries):
        j = i0+3+(e-i0-6)*k/max(1,stries-1); p = C[int(j)].lerp(C[min(len(C)-1,int(j)+1)], j%1); t = C[min(int(j)+1,len(C)-1)]-C[int(j)]; a = math.atan2(t.y,t.x)+R90; boite((p.x,-.303,p.y), (p.z*1.34,.022,.040), M['VIDE'], .008, (0,-a,0), 'strie')
    return C
def berceau(a0, a1, w=.20): bras([(*bord(a0+(a1-a0)*k/8,1.49).xz,.055,w) for k in range(9)], 'FORGE', n=6, nom='berceau')
def arceaux(*angles):
    """Arceaux d'acier a l'arriere du tambour, signature du pistolet laser."""
    for a in angles:
        for s in (-1,1): y = Vector((0,s*.15,0)); cable([bord(a-9,1.40)+y,bord(a-8.5,1.70)+y,bord(a-5,1.80)+y,bord(a+5,1.80)+y,bord(a+8.5,1.70)+y,bord(a+9,1.40)+y], .034, M['VIF'], nom='arceau')
        for k in (-9,9): p = bord(a+k,1.45); boite(p, (.09,.42,.11), M['NOIR'], .015, (0,-math.radians(a+k)+R90,0), 'pied')
def detente(x, z): cable([(x,0,z),(x+.09,0,z-.20),(x+.06,0,z-.38),(x-.03,0,z-.54)], .056, M['VIF'], [1.2,1.05,.9,.6], 'detente')
def ventre():
    """Recuperateur de recul sous le tube : remplit le ventre de l'arme, plus besoin de garde-main."""
    verin((4.10,0,-1.13),(5.42,0,-.60), .135); boite((4.12,0,-1.02), (.16,.46,.34), M['NOIR'], .03, (0,-.38,0), 'bride'); boite((5.42,0,-.56), (.12,.40,.24), M['NOIR'], .025, (0,-.38,0), 'bride'); boulon(4.12,-.23,-1.0,.042); boulon(5.42,-.20,-.52,.036)

def tambour_poignee():
    """A. Le plus proche du pistolet laser : poignee sous le tambour, grande garde qui remonte vers l'avant, arceaux a l'arriere."""
    berceau(214, 304); arceaux(126, 158, 190); ventre(); prise([(2.24,-1.18,.50),(2.12,-1.55,.41),(1.99,-2.0,.375),(1.85,-2.42,.385),(1.72,-2.80,.43)], 'BAKE', 8)
    bras([(1.98,-2.90,.055,.15),(2.72,-2.80,.050,.14),(3.42,-2.36,.045,.13),(3.92,-1.76,.050,.14),(4.14,-1.18,.075,.16)], 'SARCELLE', nom='garde'); boulon(2.02,-.15,-2.90,.045); detente(3.02,-1.34)
    for x, z in ((2.18,-1.42),(1.80,-2.62)): rosette(x, z, -.30, .052)
    manometre(1.42, -.22, -.98, .15, 1.1); boite((1.50,-.10,-.95), (.30,.24,.24), M['NOIR'], .03, (0,.7,0)); profil([(1.24,-2.72),(2.18,-2.98),(2.14,-3.09),(1.24,-2.84)], .46, M['LAITON'], 'talon', bev=.03)
def revolver():
    """B. La grosse poignee courbe que tu avais choisie, a l'echelle d'une main, couchee vers l'arriere."""
    berceau(190, 304); arceaux(126, 156); ventre(); m = [(1.98,-1.12,.54),(1.74,-1.42,.43),(1.42,-1.80,.385),(1.10,-2.16,.385),(.86,-2.48,.41),(.76,-2.74,.40)]; prise(m, 'GRIP')
    lacage([(1.52,-1.68),(1.32,-1.92),(1.14,-2.12)], .33, .41, 8, .042); [rosette(x, z, -.30, .052) for x, z in ((1.80,-1.38),(.88,-2.44))]
    profil([(.33,-2.50),(1.16,-2.80)]+rond([(1.17,-2.92),(1.02,-3.07),(.78,-3.12),(.52,-3.00),(.35,-2.80),(.31,-2.62)]), .46, M['LAITON'], 'calotte', bev=.05, seg=5); cable([(.60,0,-3.04),(.48,0,-3.14),(.46,0,-3.32),(.62,0,-3.38),(.74,0,-3.26),(.70,0,-3.10)], .034, M['VIF'], nom='anneau', cyc=True)
    cable([(2.42,0,-1.30),(2.46,0,-1.72),(2.72,0,-2.04),(3.16,0,-2.06),(3.48,0,-1.74),(3.56,0,-1.20)], .060, M['FORGE'], nom='pontet'); detente(2.96,-1.34)
    verin((1.10,0,-.42),(.72,0,-1.46), .115); boite((1.22,0,-.36), (.30,.36,.20), M['NOIR'], .03, (0,-.3,0)); bras([(.72,-1.52,.07,.12),(.92,-1.78,.06,.12),(1.10,-1.92,.05,.12)], 'FORGE', nom='biellette'); boulon(.72,-.12,-1.50,.045)
def tranchee():
    """C. Garde de couteau de tranchee : un coup de poing de laiton a pointes protege les doigts."""
    berceau(214, 304); arceaux(126, 158, 190); ventre(); prise([(2.24,-1.18,.50),(2.12,-1.55,.41),(1.99,-2.0,.375),(1.85,-2.42,.385),(1.72,-2.80,.43)], 'GRIP'); lacage([(2.07,-1.74),(1.97,-2.06),(1.88,-2.34)], .33, .40, 8, .042)
    P = [(1.96,-2.90),(2.52,-2.88),(2.90,-2.62),(3.02,-2.20),(3.04,-1.78)]; bras([(x,z,.075,.17) for x, z in P], 'LAITON', nom='coup de poing'); bras([(3.03,-1.80,.055,.13),(3.42,-1.78,.050,.12),(3.66,-1.50,.050,.12),(3.68,-1.02,.060,.13)], 'LAITON', nom='pontet'); detente(3.00,-1.30)
    for x, z, a in ((2.72,-2.80,-1.05),(2.95,-2.52,-.55),(3.05,-2.20,-.12),(3.06,-1.90,.05)): pointe((x+.04*math.cos(a),0,z+.04*math.sin(a)), (math.cos(a),0,math.sin(a)), .30, .085, 'VIF', 4)
    le_long([(0,.20),(.05,.24),(.12,.22),(.16,.12),(.42,.006)], 'VIF', (1.69,0,-2.84), (-.32,0,-1), 8, 'pointe de pommeau'); [rosette(x, z, -.30, .052) for x, z in ((2.18,-1.42),(1.78,-2.66))]
def brassard():
    """D. Poignee de pistolet plus un appui d'avant-bras horizontal, tenu par deux verins : toujours une seule main."""
    berceau(196, 304); arceaux(124, 152); ventre(); prise([(2.24,-1.18,.50),(2.14,-1.55,.41),(2.05,-2.0,.375),(1.95,-2.42,.385),(1.86,-2.78,.43)], 'BAKE', 8); [rosette(x, z, -.30, .052) for x, z in ((2.18,-1.42),(1.92,-2.62))]
    cable([(2.60,0,-1.32),(2.60,0,-1.74),(2.80,0,-2.04),(3.18,0,-2.06),(3.48,0,-1.74),(3.56,0,-1.20)], .060, M['FORGE'], nom='pontet'); detente(3.04,-1.34)
    for y in (-.26,.26): verin((1.30,y,-.52),(-.10,y,-.98), .11)
    boite((1.36,0,-.50), (.22,.74,.32), M['NOIR'], .035, (0,-.32,0), 'platine'); x = -.22; z = -1.78
    for r, h, w, mat in ((.80,.030,.34,'FORGE'),(.735,.045,.38,'CUIR')):
        A = [math.radians(-8+196*k/28) for k in range(29)]; N = [Vector((0,math.cos(a),math.sin(a))) for a in A]; balaye([Vector((x,0,z))+n*r for n in N], N, [h]*29, [w]*29, mat, 'brassard')
    for y in (-.26,.26): boite((-.14,y,-1.02), (.26,.20,.16), M['NOIR'], .03)
    for k in range(5): a = math.radians(150+k*9); p = Vector((x,.83*math.cos(a),z+.83*math.sin(a))); [tige(p+Vector((dx,0,0)), p+Vector((dx,.03*math.cos(a),.03*math.sin(a))), .030, 'LAITON', 16) for dx in (-.24,.24)]
    manometre(1.05, -.42, -.36, .15, 1.1); tige((1.05,-.42,-.36),(1.05,-.26,-.50), .03, 'LAITON')
