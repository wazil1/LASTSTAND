# Atelier : formes, matières usées et studio photo pour les armes spéciales.
# Repère : canon vers +X, haut vers +Z, côté visible vers -Y.
import bpy, bmesh, math, os, random
from mathutils import Vector, Matrix

def vide():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def lier(me, nom, mat, bev=0.0, seg=3, angle=30):
    o = bpy.data.objects.new(nom, me); bpy.context.scene.collection.objects.link(o)
    if mat: me.materials.append(mat)
    for p in me.polygons: p.use_smooth = True
    me.set_sharp_from_angle(angle=math.radians(38))
    if bev:
        m = o.modifiers.new('b', 'BEVEL'); m.width = bev; m.segments = seg
        m.limit_method = 'ANGLE'; m.angle_limit = math.radians(angle); m.harden_normals = True
    return o

def depuis_bm(bm, nom, mat, bev=0, seg=3):
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(nom); bm.to_mesh(me); bm.free()
    return lier(me, nom, mat, bev, seg)

def lisse(pts, n=8):
    """Contour fermé arrondi (Catmull-Rom)."""
    r = []; N = len(pts)
    for i in range(N):
        a, b, c, d = (Vector(pts[(i+k-1) % N]) for k in range(4))
        for j in range(n):
            t = j/n
            r.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3))
    return [(v[0], v[1]) for v in r]

def profil(pts, larg, mat, nom='profil', y=0, bev=.03, seg=3):
    """Contour (x,z) extrudé sur la largeur."""
    bm = bmesh.new()
    a = [bm.verts.new((x, y-larg/2, z)) for x, z in pts]
    b = [bm.verts.new((x, y+larg/2, z)) for x, z in pts]
    bm.faces.new(a); bm.faces.new(b[::-1])
    for i in range(len(pts)):
        j = (i+1) % len(pts); bm.faces.new((a[i], a[j], b[j], b[i]))
    return depuis_bm(bm, nom, mat, bev, seg)

def boite(c, t, mat, bev=.02, rot=(0,0,0), nom='boite'):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=t, verts=bm.verts)
    o = depuis_bm(bm, nom, mat, bev); o.location = c; o.rotation_euler = rot; return o

def tour(prof, mat, pos=(0,0,0), axe='X', n=48, nom='tour', bev=0, ferme=False):
    """Pièce de révolution, prof = [(long, rayon)...]. ferme : relie le dernier point au premier."""
    bm = bmesh.new(); an = []
    for l, r in prof:
        an.append([bm.verts.new((l, r*math.cos(2*math.pi*k/n), r*math.sin(2*math.pi*k/n))) for k in range(n)])
    m = len(an)
    for i in range(m if ferme else m-1):
        A, B = an[i], an[(i+1) % m]
        for k in range(n): bm.faces.new((A[k], A[(k+1) % n], B[(k+1) % n], B[k]))
    if not ferme: bm.faces.new(an[0]); bm.faces.new(an[-1])
    o = depuis_bm(bm, nom, mat, bev)
    if axe == 'Y': o.rotation_euler = (0, 0, -math.pi/2)      # +long vers -Y (vers la caméra)
    if axe == 'Z': o.rotation_euler = (0, -math.pi/2, 0)
    o.location = pos; return o

def tube(x0, x1, r, ep, mat, y=0, z=0, nom='tube'):
    c = .018
    return tour([(x0,r),(x1-c,r),(x1,r-c),(x1,r-ep),(x0,r-ep)], mat, (0,y,z), ferme=True, nom=nom)

def cable(pts, r, mat, rayons=None, nom='cable', cyc=False, res=16):
    cu = bpy.data.curves.new(nom, 'CURVE'); cu.dimensions = '3D'; cu.bevel_depth = r
    cu.bevel_resolution = 8; cu.resolution_u = res; cu.use_fill_caps = True
    s = cu.splines.new('BEZIER'); s.bezier_points.add(len(pts)-1); s.use_cyclic_u = cyc
    for i, p in enumerate(pts):
        b = s.bezier_points[i]; b.co = p; b.handle_left_type = b.handle_right_type = 'AUTO'
        if rayons: b.radius = rayons[i]
    o = bpy.data.objects.new(nom, cu); bpy.context.scene.collection.objects.link(o); cu.materials.append(mat); return o

def vis(x, y, z, mat, noir, r=.055, a=None):
    s = -1 if y < 0 else 1
    o = tour([(0,r*1.12),(.02,r*1.12),(.035,r),(.05,r*.8)], mat, (x,y,z), n=24, nom='vis')
    o.rotation_euler = (0, 0, s*math.pi/2)
    boite((x, y+s*.048, z), (r*1.5, .012, r*.26), noir, 0, (0, a if a is not None else random.uniform(0,3), 0), 'fente')

def texte(s, pos, taille, mat, prof=.01):
    cu = bpy.data.curves.new('texte', 'FONT'); cu.body = s; cu.size = taille; cu.extrude = prof
    cu.align_x = 'CENTER'; cu.align_y = 'CENTER'
    f = r'C:\Windows\Fonts\impact.ttf'
    if os.path.exists(f): cu.font = bpy.data.fonts.load(f, check_existing=True)
    o = bpy.data.objects.new('texte', cu); bpy.context.scene.collection.objects.link(o)
    o.location = pos; o.rotation_euler = (math.pi/2, 0, 0); cu.materials.append(mat); return o

# ---------- matières ----------
class G:
    def __init__(s, nom):
        s.m = bpy.data.materials.new(nom); s.m.use_nodes = True; s.t = s.m.node_tree; s.p = s.t.nodes.get('Principled BSDF')
        s.pos = s.n('ShaderNodeNewGeometry')
    def n(s, typ, **k):
        x = s.t.nodes.new(typ)
        for a, v in k.items(): setattr(x, a, v)
        return x
    def l(s, a, b): s.t.links.new(a, b)
    def bruit(s, ech, det=8, rug=.6, etire=(1,1,1)):
        mp = s.n('ShaderNodeMapping'); mp.inputs['Scale'].default_value = etire; s.l(s.pos.outputs['Position'], mp.inputs['Vector'])
        b = s.n('ShaderNodeTexNoise'); b.inputs['Scale'].default_value = ech; b.inputs['Detail'].default_value = det; b.inputs['Roughness'].default_value = rug
        s.l(mp.outputs[0], b.inputs['Vector']); return b.outputs[0]
    def rampe(s, f, a, b, va=0, vb=1):
        r = s.n('ShaderNodeMapRange'); r.clamp = True
        for k, v in zip(('From Min','From Max','To Min','To Max'), (a,b,va,vb)): r.inputs[k].default_value = v
        s.l(f, r.inputs['Value']); return r.outputs[0]
    def op(s, o, a, b=None):
        m = s.n('ShaderNodeMath', operation=o); m.use_clamp = True
        for i, v in enumerate((a, b)):
            if v is None: continue
            if isinstance(v, (int, float)): m.inputs[i].default_value = v
            else: s.l(v, m.inputs[i])
        return m.outputs[0]
    def mel(s, f, a, b):
        m = s.n('ShaderNodeMix', data_type='RGBA'); s.l(f, m.inputs[0])
        for i, v in ((6, a), (7, b)):
            if isinstance(v, tuple): m.inputs[i].default_value = (*v, 1)
            else: s.l(v, m.inputs[i])
        return m.outputs[2]
    def aretes(s, r=.03):
        b = s.n('ShaderNodeBevel', samples=4); b.inputs['Radius'].default_value = r
        d = s.n('ShaderNodeVectorMath', operation='DOT_PRODUCT'); s.l(b.outputs[0], d.inputs[0]); s.l(s.pos.outputs['Normal'], d.inputs[1])
        return s.op('SUBTRACT', 1.0, d.outputs['Value'])
    def creux(s, dist=.25):
        a = s.n('ShaderNodeAmbientOcclusion', samples=3); a.inputs['Distance'].default_value = dist
        return s.op('SUBTRACT', 1.0, a.outputs['AO'])
    def relief(s, h, force=.2, dist=.02):
        b = s.n('ShaderNodeBump'); b.inputs['Strength'].default_value = force; b.inputs['Distance'].default_value = dist
        s.l(h, b.inputs['Height']); s.l(b.outputs[0], s.p.inputs['Normal'])

def metal(nom, col, rug=.38, nu=(.55,.54,.52), usure=1.0, rouille=.5, givre=None, metallic=1.0):
    """Métal bronzé ou peint : arêtes à nu, crasse dans les creux, rouille, rayures ; givre = (x début, x plein)."""
    g = G(nom); gros = g.bruit(2.2); fin = g.bruit(14); ray = g.bruit(5, 3, .5, (1.2, 9, 26))
    ar = g.op('MULTIPLY', g.rampe(g.aretes(), .015, .12), g.rampe(fin, .38, .58, .15, 1))
    ar = g.op('MULTIPLY', g.op('ADD', ar, g.op('MULTIPLY', g.rampe(ray, .66, .72), g.rampe(gros, .5, .62))), usure)
    cr = g.op('MULTIPLY', g.rampe(g.creux(), .12, .6), g.rampe(fin, .3, .6, .35, 1))
    ro = g.op('MULTIPLY', g.op('MULTIPLY', g.rampe(g.op('ADD', g.op('MULTIPLY', gros, .8), g.op('MULTIPLY', cr, .25)), .46, .6), g.rampe(fin, .42, .6)), rouille)
    base = g.mel(g.rampe(gros, .35, .65), col, tuple(c*.62 for c in col))
    c = g.mel(ar, base, nu); c = g.mel(ro, c, (.16, .05, .018)); c = g.mel(g.op('MULTIPLY', cr, .85), c, (.012, .010, .008))
    r = g.op('ADD', g.rampe(fin, .3, .7, rug-.1, rug+.16), g.op('MULTIPLY', g.op('ADD', ro, cr), .4))
    me = g.op('SUBTRACT', g.op('ADD', ar, metallic), g.op('ADD', ro, g.op('MULTIPLY', cr, .6)))
    h = g.op('SUBTRACT', g.op('ADD', g.op('MULTIPLY', fin, .5), g.op('MULTIPLY', ro, .4)), g.op('MULTIPLY', g.rampe(ray, .64, .72), .35))
    if givre:
        sp = g.n('ShaderNodeSeparateXYZ'); g.l(g.pos.outputs['Position'], sp.inputs[0])
        cri = g.bruit(9, 12, .75)
        gi = g.rampe(g.op('ADD', g.rampe(sp.outputs[0], givre[0], givre[1], 0, .5), g.op('MULTIPLY', cri, .5)), .5, .68)
        gi = g.op('MULTIPLY', gi, g.rampe(g.bruit(60, 4), .3, .6, .55, 1))
        c = g.mel(gi, c, (.72, .85, .92)); r = g.op('ADD', r, g.op('MULTIPLY', gi, .35)); me = g.op('SUBTRACT', me, gi)
        h = g.op('ADD', h, g.op('MULTIPLY', gi, .7))
    g.l(c, g.p.inputs['Base Color']); g.l(r, g.p.inputs['Roughness']); g.l(me, g.p.inputs['Metallic']); g.relief(h, .35, .012)
    return g.m

def bois(nom, col=(.062,.026,.012)):
    g = G(nom)
    v = g.bruit(3, 6, .65, (.7, 7, 9)); f = g.bruit(9, 5, .7, (.8, 14, 22)); gros = g.bruit(2.5)
    c = g.mel(g.rampe(v, .35, .65), tuple(x*.35 for x in col), tuple(min(1, x*1.9) for x in col))
    c = g.mel(g.op('MULTIPLY', g.rampe(f, .55, .7), .6), c, (.02, .008, .004))
    ar = g.op('MULTIPLY', g.rampe(g.aretes(.06), .01, .1), g.rampe(gros, .35, .6)); c = g.mel(g.op('MULTIPLY', ar, .7), c, (.2, .115, .062)); c = g.mel(g.op('MULTIPLY', g.rampe(g.bruit(1.7), .48, .66), .75), c, (.010, .006, .004))
    c = g.mel(g.op('MULTIPLY', g.rampe(g.creux(.3), .15, .6), .9), c, (.008, .005, .003))
    g.l(c, g.p.inputs['Base Color']); g.l(g.rampe(f, .3, .7, .36, .68), g.p.inputs['Roughness'])
    g.relief(g.op('SUBTRACT', 1.0, g.rampe(f, .5, .72)), .35, .015); return g.m

def cuir(nom, col=(.045,.02,.011)):
    g = G(nom); v = g.n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value = 26; g.l(g.pos.outputs['Position'], v.inputs['Vector'])
    b = g.bruit(5); c = g.mel(g.rampe(b, .35, .65), col, tuple(x*2.6 for x in col))
    c = g.mel(g.op('MULTIPLY', g.rampe(g.aretes(.05), .02, .15), .7), c, (.22, .12, .06))
    g.l(c, g.p.inputs['Base Color']); g.l(g.rampe(b, .3, .7, .45, .75), g.p.inputs['Roughness']); g.relief(v.outputs[0], .3, .015); return g.m

def simple(nom, col, rug=.5, met=0.0, emi=None, force=0):
    g = G(nom); g.p.inputs['Base Color'].default_value = (*col, 1); g.p.inputs['Roughness'].default_value = rug; g.p.inputs['Metallic'].default_value = met
    if emi: g.p.inputs['Emission Color'].default_value = (*emi, 1); g.p.inputs['Emission Strength'].default_value = force
    return g.m

def glace(nom, col=(.62,.88,1), emi=(.1,.5,1), force=.35):
    g = G(nom); b = g.bruit(4, 10, .7); f = g.bruit(1.6, 3, .5, (3, 1, 1))
    g.l(g.mel(g.rampe(b, .42, .62), col, (.93, .98, 1)), g.p.inputs['Base Color'])
    g.l(g.rampe(b, .4, .68, .04, .5), g.p.inputs['Roughness']); g.p.inputs['IOR'].default_value = 1.31
    g.l(g.rampe(b, .45, .7, .95, .35), g.p.inputs['Transmission Weight'])
    g.p.inputs['Emission Color'].default_value = (*emi, 1); g.l(g.rampe(f, .35, .7, force*.2, force), g.p.inputs['Emission Strength'])
    g.relief(b, .6, .04); return g.m

# ---------- studio ----------
def studio(cible, vues, ech=160, res=(1920,1080), cle=(1,.86,.7), contre=(.45,.75,1)):
    sc = bpy.context.scene; sc.render.engine = 'CYCLES'; cy = sc.cycles
    pr = bpy.context.preferences.addons['cycles'].preferences
    for t in ('OPTIX', 'CUDA'):
        try:
            pr.compute_device_type = t; pr.get_devices()
            for d in pr.devices: d.use = d.type == t
            if any(d.use for d in pr.devices): cy.device = 'GPU'; break
        except Exception as e: print('GPU', t, e)
    print('RENDU', cy.device, [d.name for d in pr.devices if d.use])
    cy.samples = ech; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .04; cy.use_denoising = True
    cy.max_bounces = 14; cy.transmission_bounces = 14; cy.sample_clamp_indirect = 4
    sc.render.resolution_x, sc.render.resolution_y = res; sc.render.use_persistent_data = True
    sc.view_settings.view_transform = 'AgX'
    try: sc.view_settings.look = 'AgX - Medium High Contrast'
    except Exception: pass
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes.get('Background')
    hd = os.path.join(bpy.utils.resource_path('LOCAL'), 'datafiles', 'studiolights', 'world', 'studio.exr')
    if os.path.exists(hd):
        e = nt.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(hd); nt.links.new(e.outputs[0], bg.inputs[0])
    else: bg.inputs[0].default_value = (.05,.07,.09,1)
    bg.inputs[1].default_value = .22
    def aire(p, vers, t, col, f, ty=None):
        l = bpy.data.lights.new('l', 'AREA'); l.shape = 'RECTANGLE'; l.size = t; l.size_y = ty or t; l.color = col; l.energy = f
        o = bpy.data.objects.new('l', l); sc.collection.objects.link(o); o.location = p
        o.rotation_euler = (Vector(vers)-Vector(p)).to_track_quat('-Z','Y').to_euler(); o.visible_camera = False; return o
    c = Vector(cible)
    aire(c+Vector((-3,-5,5.5)), c, 2.6, cle, 620)
    fil = aire(c+Vector((1,4,3.6)), c, 5, contre, 900, 1)
    aire(c+Vector((6,-1.5,-1.5)), c, 2, contre, 170)
    aire(c+Vector((0,-7,-1)), c, 7, (.8,.9,1), 90, 1)
    aire(c+Vector((1.5,-5,-4.5)), c+Vector((1.5,0,-.6)), 3, (.85,.92,1), 190)          # debouche le dessous : lames et machoire
    fd = G('fond'); b = fd.bruit(.35, 8); fd.l(fd.mel(fd.rampe(b,.3,.7),(.010,.016,.019),(.035,.05,.055)), fd.p.inputs['Base Color']); fd.p.inputs['Roughness'].default_value = .8
    mur = boite(c+Vector((0,7,0)), (60,.1,40), fd.m, 0, nom='fond')
    dos = [boite(c+Vector((0,-9,0)), (60,.1,40), fd.m, 0, nom='fond dos'), aire(c+Vector((-3,5,4.5)), c, 2.6, cle, 520), aire(c+Vector((0,7,-1)), c, 7, (.8,.9,1), 90, 1)]; [setattr(dos[0], k, False) for k in ('visible_diffuse','visible_glossy','visible_transmission','visible_shadow')]
    if any(len(v) > 4 for v in vues): boite(c+Vector((12,0,0)), (.1,60,40), fd.m, 0, nom='fond joueur')
    ca = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', ca); sc.collection.objects.link(o); sc.camera = o
    ca.clip_end = 200
    for cam, focale, sortie, *vers in vues:                 # 4e élément facultatif : point visé en gros plan
        v = Vector(vers[0]) if vers else c
        ca.dof.use_dof = len(vers) == 1; ca.dof.focus_distance = max(.1, (v-Vector(cam)).length-.35); ca.dof.aperture_fstop = .9
        ca.lens = focale; o.location = cam; o.rotation_euler = (v-Vector(cam)).to_track_quat('-Z','Y').to_euler()
        der = len(vers) == 1 and Vector(cam).y > c.y+1; fil.data.energy = 260 if der else 900; mur.hide_render = der
        for q in dos: q.hide_render = not (der or (len(vers) > 1 and q is not dos[0]))          # vue du joueur : eclairee aussi du cote gauche
        sc.render.filepath = sortie; bpy.ops.render.render(write_still=True)
