# Recette Roblox du 57B Chalumeau, version de base oA (FINI.md du 26/12/2026). Numeros : morceaux.txt
import math
ARME = 'armes/57B-chalumeau'; MODULES = ('reacteur','monobloc'); FONCTION = 'monobloc.construire:oA'; GRAINE = 572; NOMBRE = 162
_G = 'armes/57B-chalumeau/rendus/v14-finale/'; REFERENCE = _G+'oA5.png'; CAM = (4.2,-12.5,2.0)
REFERENCES = {'gauche': dict(d=CAM, tourner=(-9,8,4.5), zoom=.92)}      # pas d'image officielle de ce cote pour la base : l'original est rendu par comparer.py
CUITS = ('ombre',); DECIMER = dict(monobloc=13000, texte=260); MIROIR = {0}
EMPILER = 'monobloc,capsule,jonc,vis,manometre,tour,poignee,volet,joint,volet interieur,barre'.split(',')
Z = .27
PIECES = {
  'Coque': dict(atlas='coque'), 'Details': dict(atlas='details'), 'Detente': dict(atlas='details', pivot=(2.23,0,-.33)),
  'Aiguille_Droite': dict(atlas='details', pivot=(1.025,-.65,.345)), 'Aiguille_Gauche': dict(atlas='details', pivot=(1.025,.65,.345)),
  'Foyer': dict(atlas='feu'), 'Bouche': dict(atlas='feu'),
  **{'Volet_%02d' % (k+1): dict(atlas='volets', pivot=(5.86, .636*math.sin(k*math.radians(24)), Z+.636*math.cos(k*math.radians(24)))) for k in range(15)}}      # volet, joint et volet interieur : charniere commune
TAILLES = dict(feu=512); TAILLE = 1024
ATTACHES = dict(Bouche=(6.02,0,Z), Bord=(6.66,0,Z), MainDroite=(1.75,0,-.55), MainGauche=(3.65,0,-.75))
def avant_cuisson(H):
    """Le 57 est une lettre plate posee sur une bouteille ronde : ses bords sortaient de la zone lue. On l'enroule sur la bouteille avant de le peindre."""
    import bpy, bmesh
    from mathutils import Vector
    for i in (95, 96):
        o = H[i]; me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(o.matrix_world); c = [Vector(k) for k in H[{95: 3, 96: 49}[i]].bound_box]; M_ = H[{95: 3, 96: 49}[i]].matrix_world; c = [M_ @ k for k in c]
        y = (min(k.y for k in c)+max(k.y for k in c))/2; z = (min(k.z for k in c)+max(k.z for k in c))/2; R = (max(k.z for k in c)-min(k.z for k in c))/2
        bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.triangulate(bm, faces=bm.faces)
        for _ in range(4): bmesh.ops.subdivide_edges(bm, edges=[e for e in bm.edges if e.calc_length() > .008], cuts=1); bmesh.ops.triangulate(bm, faces=bm.faces)
        m = sum((v.co for v in bm.verts), Vector())/len(bm.verts); n = Vector((0, m.y-y, m.z-z)).normalized(); d = [Vector((0, v.co.y-y, v.co.z-z)).dot(n) for v in bm.verts]; s = (min(d)+max(d))/2; plat = max(d)-min(d) < .001
        for v, k in zip(bm.verts, d): r = Vector((0, v.co.y-y, v.co.z-z)); q = r.normalized()*(R+(.005 if plat or k > s else .001)); v.co = (v.co.x, y+q.y, z+q.z)
        bm.normal_update(); bm.to_mesh(me); bm.free(); p = bpy.data.objects.new(o.name+' enroule', me); o.users_collection[0].objects.link(p); o.hide_render = True
        if not me.materials: me.materials.append(o.material_slots[0].material)
        H[i] = p; print('CTRL 57 enroule', i, 'rayon %.3f' % R, 'epaisseur %.4f' % (max(d)-min(d)))
def piece(i):
    if i == 0: return 'Coque'
    if i == 1: return 'Foyer'
    if i == 2: return 'Detente'
    if i == 34: return 'Aiguille_Droite'
    if i == 80: return 'Aiguille_Gauche'
    if i <= 96: return 'Details'
    if i <= 141: return 'Volet_%02d' % ((i-97)//3+1)
    return 'Bouche'
def famille(i): return 2 if i == 49 else int(i in (6, 52))      # les deux bouteilles du bas n'ont pas le numero 57
def classe(i, nom): return 0
SEPARER = ('Aiguille_Droite','Aiguille_Gauche')      # cuites a part : sinon elles sont peintes sur les cadrans et on en voit deux quand elles tournent
CAGES = {0: .014}
JOUEUR = ((-1.5,1.35,1.75), (6.0,.10,-.10), 26)