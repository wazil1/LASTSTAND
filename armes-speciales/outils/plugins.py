# Les plugins Blender, appelables depuis le script d'une arme. Fichier commun aux 7 armes : ne pas le modifier depuis une discussion.
#   import sys; sys.path.append(r'...\outils'); import plugins as pl      puis pl.boulon_vrai(...), pl.casser(...)
# Chaque fonction rend un objet (ou une liste) place, a l'echelle demandee, avec la matiere donnee.
# axe : direction de la piece, par exemple (0,-1,0) pour une tete de boulon tournee vers le cote visible.
import bpy, addon_utils, os
from mathutils import Vector, Matrix

NOMS = ('boltfactory', 'extra_mesh_objects', 'extra_curve_objectes', 'cell_fracture', 'tech_cables', 'mecanica_blender', 'mat_baker')
def activer(nom):
    # vide() remet Blender a zero et desactive tout : on demande l'etat reel a chaque fois.
    m = 'bl_ext.blender_org.' + nom
    if not addon_utils.check(m)[1] and not addon_utils.enable(m, default_set=False): raise RuntimeError('plugin absent : ' + nom)
def _seul(o):
    for x in list(bpy.context.selected_objects): x.select_set(False)
    o.select_set(True); bpy.context.view_layer.objects.active = o
def _nouveaux(f):
    avant = set(bpy.data.objects); f(); return [o for o in bpy.data.objects if o not in avant]
def _matiere(o, mat):
    if mat and hasattr(o.data, 'materials'): o.data.materials.clear(); o.data.materials.append(mat)
def _poser(o, pos, axe, ech):
    q = Vector((0, 0, 1)).rotation_difference(Vector(axe).normalized())
    o.matrix_world = Matrix.LocRotScale(Vector(pos), q, Vector((ech,)*3)); return o
def _lisse(o, angle=.6):
    _seul(o); bpy.ops.object.shade_smooth_by_angle(angle=angle)

TETES = {'hexa': 'bf_Head_Hex', 'cylindre': 'bf_Head_Cap', 'dome': 'bf_Head_Dome', 'plate': 'bf_Head_Pan', 'fraisee': 'bf_Head_CounterSink', '12pans': 'bf_Head_12Pnt', 'sans': 'bf_Head_None'}
EMPREINTES = {None: 'bf_Bit_None', 'allen': 'bf_Bit_Allen', 'torx': 'bf_Bit_Torx', 'cruci': 'bf_Bit_Philips'}
def boulon_vrai(pos, axe=(0, -1, 0), d=.06, L=.12, tete='hexa', empreinte=None, mat=None, div=24):
    '''Boulon a vrai filetage. d : diametre de la tige, L : longueur filetee. La tete est du cote de axe.'''
    activer('boltfactory')
    o = _nouveaux(lambda: bpy.ops.mesh.bolt_add(bf_Model_Type='bf_Model_Bolt', bf_Head_Type=TETES[tete], bf_Bit_Type=EMPREINTES[empreinte], bf_Thread_Length=3*L/d, bf_Div_Count=div))[0]
    return _mesure(o, d/3, pos, axe, mat)
def ecrou_vrai(pos, axe=(0, -1, 0), d=.06, mat=None, frein=False):
    activer('boltfactory')
    o = _nouveaux(lambda: bpy.ops.mesh.bolt_add(bf_Model_Type='bf_Model_Nut', bf_Nut_Type='bf_Nut_Lock' if frein else 'bf_Nut_Hex', bf_Div_Count=24))[0]
    return _mesure(o, d/3, pos, axe, mat)
def _mesure(o, ech, pos, axe, mat):
    # BoltFactory peut appliquer l'unite de la scene : on ramene l'ecrou ou la tete M3 (5,5 sur plats) a sa taille nominale.
    x = max(v.co.x for v in o.data.vertices) - min(v.co.x for v in o.data.vertices); u = 1.0 if x > 1 else 1000.0
    _matiere(o, mat); _lisse(o); return _poser(o, pos, axe, ech*u)

def engrenage(pos, axe=(0, -1, 0), r=.3, dents=20, ep=.08, trou=.06, mat=None, helice=0.0):
    '''Roue dentee pleine percee (Extra Mesh Objects). r : rayon a mi-dent.'''
    activer('extra_mesh_objects'); h = 3.14159*r/dents*.62
    o = _nouveaux(lambda: bpy.ops.mesh.primitive_gear(number_of_teeth=dents, radius=r, addendum=h, dedendum=h, base=max(.005, r-h-trou), width=ep/2, skew=helice))[0]
    _matiere(o, mat); _lisse(o, .5); return _poser(o, pos, axe, 1)

def ressort_vrai(pos, axe=(1, 0, 0), r=.08, L=.5, tours=9, fil=.014, mat=None):
    '''Ressort helicoidal (Extra Curve Objects). pos : le depart du ressort.'''
    activer('extra_curve_objectes')
    o = _nouveaux(lambda: bpy.ops.curve.spirals(spiral_type='ARCH', turns=tours, steps=24, radius=r, dif_z=L/tours, dif_radius=0, edit_mode=False))[0]
    o.data.dimensions = '3D'; o.data.bevel_depth = fil; o.data.bevel_resolution = 4; _matiere(o, mat); return _poser(o, pos, axe, 1)

def casser(o, morceaux=20, irregulier=.6, joint=.004, ecart=0.0, mat_interieur=None, graine=1):
    '''Remplace un maillage ferme par ses eclats (Cell Fracture). ecart : 0 = fissures, .1 = morceaux ecartes. Rend la liste des eclats.'''
    import random
    activer('cell_fracture'); random.seed(graine); _seul(o); bpy.context.view_layer.update()
    if mat_interieur: o.data.materials.append(mat_interieur)
    g = bpy.data.meshes.new('germes'); b0 = [Vector(b) for b in o.bound_box]; bas = Vector(map(min, zip(*b0))); haut = Vector(map(max, zip(*b0)))
    g.from_pydata([[random.uniform(bas[i], haut[i]) for i in range(3)] for _ in range(morceaux)], [], []); germes = bpy.data.objects.new('germes', g); bpy.context.scene.collection.objects.link(germes); germes.parent = o; bpy.context.view_layer.update()
    c = o.matrix_world @ (sum((Vector(b) for b in o.bound_box), Vector())/8)
    n = _nouveaux(lambda: bpy.ops.object.add_fracture_cell_objects(source={'VERT_CHILD'}, source_limit=morceaux, source_noise=irregulier, margin=joint, material_index=len(o.data.materials)-1 if mat_interieur else 0, use_remove_original=False))
    bpy.data.objects.remove(germes, do_unlink=True)
    if not n: raise RuntimeError('Cell Fracture n a rien produit : le maillage doit etre ferme')
    bpy.data.objects.remove(o, do_unlink=True); bpy.context.view_layer.update()
    if ecart:
        for e in n: e.location += (e.matrix_world.translation - c)*ecart
    return n

def cables_vivants(o, style='POWER', nombre=12, grosseur=1.0, graine=1, mat=None):
    '''Faisceau de cables qui rampe sur la surface de o (Tech Cables). style : POWER, ROPE, BRAID, TRUNK, WIRES, PIPES, VINES, SCIFI, FIBRE, CLEAN.'''
    activer('tech_cables'); _seul(o); bpy.context.view_layer.update(); avant = set(bpy.data.objects)
    bpy.ops.tech_cables.generate(); S = o.tc_system; bpy.ops.tech_cables.preset(preset=style)
    S.seed = graine; S.count = nombre; S.branch_only = 0.0; S.style.sides = min(S.style.sides, 8); S.style.smooth = min(S.style.smooth, 2)
    S.style.radius *= grosseur
    _seul(o); bpy.ops.tech_cables.generate(); _seul(o)
    if not [x for x in bpy.data.objects if x not in avant and x.type in ('MESH', 'CURVE')]: raise RuntimeError('Tech Cables : aucune place, essayer nombre plus petit ou un maillage plus dense')
    bpy.ops.tech_cables.bake()
    n = [x for x in bpy.data.objects if x not in avant and x.type in ('MESH', 'CURVE')]
    for x in n: _matiere(x, mat)
    return n

def moteur(pos, axe=(1, 0, 0), ech=.3, cylindres=2, forme='V', angle=1.57, mat=None):
    '''Moteur a pistons (Mecanica) : vilebrequin, bielles, pistons, chemises. axe : direction du vilebrequin (0,-1,0 montre le V de face). forme : INLINE, V, BOXER.'''
    activer('mecanica_blender'); bpy.context.scene.cursor.location = (0, 0, 0)
    n = _nouveaux(lambda: bpy.ops.mech.add_engine(cylinders=cylindres, layout_type=forme, bank_angle=angle)); return _groupe(n, pos, axe, ech, mat, (1, 0, 0))
def roulement(pos, axe=(0, -1, 0), r=.2, trou=.09, ep=.08, mat=None):
    activer('mecanica_blender'); bpy.context.scene.cursor.location = (0, 0, 0)
    n = _nouveaux(lambda: bpy.ops.mech.add_bearing(r_in=trou, r_out=r, width=ep)); return _groupe(n, pos, axe, 1, mat)
def _groupe(n, pos, axe, ech, mat, origine=(0, 0, 1)):
    bpy.context.view_layer.update(); q = Vector(origine).rotation_difference(Vector(axe).normalized()); T = Matrix.LocRotScale(Vector(pos), q, Vector((ech,)*3))
    dg = bpy.context.evaluated_depsgraph_get(); l = []
    for o in n:                                    # copies figees : Mecanica remet ses propres pieces en place a chaque image
        if o.type != 'MESH': continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); c = bpy.data.objects.new('meca ' + o.name, me); bpy.context.scene.collection.objects.link(c); c.matrix_world = T @ o.matrix_world; _matiere(c, mat); l.append(c)
    for o in n: bpy.data.objects.remove(o, do_unlink=True)
    bpy.context.scene.mech.links.clear(); return l
def cuire_textures(o, dossier, resolution='1024', ech=8, cartes=('basecolor', 'normal', 'roughness', 'metallic')):
    '''Transforme les matieres d'un objet en images PNG (Mat-Baker), pour Roblox. L'objet doit avoir des UV.'''
    activer('mat_baker'); os.makedirs(dossier, exist_ok=True); _seul(o); s = bpy.context.scene.mat_baker
    s.output_dir = dossier; s.scope = 'ACTIVE' if 'ACTIVE' in _choix(s, 'scope') else _choix(s, 'scope')[0]; s.bake_mode = 'OBJECT'; s.samples = ech
    if resolution in _choix(s, 'resolution'): s.resolution = resolution
    for p in s.bl_rna.properties:
        if p.identifier.startswith('map_'): setattr(s, p.identifier, p.identifier[4:] in cartes)
    return bpy.ops.mat_baker.export_pack()
def _choix(s, nom):
    p = s.bl_rna.properties[nom]; return [i.identifier for i in p.enum_items] if p.type == 'ENUM' else []
