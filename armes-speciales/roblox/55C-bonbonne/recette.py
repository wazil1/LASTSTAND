# Recette Roblox de la 55C Bonbonne, la sarbacane a la vipere (FINI.md du 26/12/2026). Numeros : morceaux.txt
import os, sys
# Ni poignee, ni detente, ni crosse : demande de l'utilisateur. Deux viperes : bouteille x < 4,6 (numeros 10 a 31), gueule x > 5,5.
ARME = 'armes/55C-bonbonne'; FONCTION = 'p55S+finir'; GRAINE = 617; NOMBRE = 434
_G = 'armes/55C-bonbonne/rendus/v20-finale/'; REFERENCE = _G+'armeD.png'
REFERENCES = {'gauche': dict(image=_G+'dosD.png', direct=lambda arme: (lambda q: (q[1], q[2], tuple(q[0])))(arme.cadrer((-5.5,11,4.2)))),
              'joueur': dict(image=_G+'joueurD.png', direct=lambda arme: (arme.Vector((1.6,1.12,1.18)), 24, (8,.86,.0), 'net')),
              'bouteille': dict(image=_G+'d3.png', direct=lambda arme: _gros(arme, 2)), 'tete': dict(image=_G+'d1.png', direct=lambda arme: _gros(arme, 0))}
def _gros(arme, i): p, v, l = arme.DET[i]; return (arme.Vector(p)+arme.Vector(v).normalized()*l, 72, p)
COUPER_LONG = True; CUITS = ('ombre',); DECIMER = {}; GARDER = {28, 31}
CUITS_NUM = set(range(322,338)) | set(range(341,357))        # rivets des sangles : 0,004 de rayon, dans l'image
EMPILER = 'touffe,culot,acide ampoule,ecrou fleche,embout fleche,aiguille,venin,dent,dent bas,crochet,boulon,rivet cone,boucle,cuir boucle,oeil'.split(',')
XC = (5.20,0,0); XM = (5.75,0,.02)
PIECES = {'Tube': dict(atlas='tube'), 'Vipere': dict(atlas='vipere'), 'Embouchure': dict(atlas='metal'), 'Bouteille': dict(atlas='metal'), 'Osier': dict(atlas='osier'),
  'Vitre': dict(atlas='vitre', alpha=(.90,.5)), 'Fond': dict(atlas='fond', interieur=True), 'Contenu': dict(atlas='contenu'),
  'Barillet': dict(atlas='chargeur'), 'Chargeur': dict(atlas='chargeur', pivot=XC), **{'Fleche_%02d' % (k+1): dict(atlas='chargeur', pivot=XC) for k in range(16)},
  'Gueule': dict(atlas='gueule'), 'Machoire': dict(atlas='machoire', pivot=XM)}
TAILLES = dict(vitre=512, fond=512, contenu=512, machoire=512); TAILLE = 1024
RETOUCHES = dict(vitre=dict(couleur=(1.1,.95,.35)), tube=dict(force=.75), contenu=dict(couleur=1.25))
ATTACHES = dict(Bouche=(6.2,0,0), Lueur=(6.08,0,-.01), Souffle=(0,0,0), MainDroite=(1.55,0,-.14), MainGauche=(3.10,0,-.14), Bouteille=(4.22,-.68,.0))
def dans(i, *p): return any(a <= i <= b for a, b in p)
def piece(i):
    """'' : pas repris (bulles, lueur interieure, radicelles ; verre des flechettes : le liquide prend sa place)."""
    if i == 0: return 'Vitre'
    if i == 1: return 'Fond'
    if i <= 9: return ''
    if i <= 108: return 'Contenu' if i <= 31 or i >= 96 or RACINES(i) else ''
    if i <= 157: return 'Osier'
    if i <= 186: return 'Bouteille'
    if i == 187: return 'Tube'
    if i == 188: return 'Embouchure'
    if i == 189: return 'Vipere'
    if i <= 191: return 'Barillet'
    if i == 192: return 'Chargeur'
    if i <= 320: return '' if (i-193) % 8 == 0 else 'Fleche_%02d' % ((i-193)//8+1)
    if i <= 358: return 'Chargeur'
    if i in (365,375,377,378,380,382) or dans(i, (388,392), (401,405), (415,417)): return 'Machoire'
    return 'Gueule'
def RACINES(i): return 32 <= i <= 95 and (i-32) % 4 == 0      # une racine puis ses trois radicelles
def classe(i, nom): return 1 if nom.startswith('touffe') else 2 if i == 187 else 0
CAGES = {0: .012, 1: .010, 2: .006}
def formes(arme, vx):
    """Formes propres a cette arme, plus simples. Memes tirages au sort que l'original."""
    f_corps, f_touffe, f_cable, f_tour, f_billes = arme.corps, arme.touffe, arme.cable, arme.tour, arme.billes; import math
    def corps(ctl, larg, dorsal, mat, nom='serpent', pas=.012, n=26):
        p, k = {'corps vipere': (.045,18), 'serpent': (.11,8), 'cou bronze': (.07,24), 'cone': (.10,36)}.get(nom, (.05,16)); L = (len(arme.pas_egaux(arme.courbe([tuple(v) for v in ctl], 12), pas))-1)*pas
        return f_corps(ctl, larg, dorsal, mat, nom, L/max(1, round(L/p))*(1-1e-6), k)
    def touffe(mat, x0, L, R):
        arme.tour = vx['tour']
        try: o = f_touffe(mat, x0, L, R)
        finally: arme.tour = tour
        q = vx['tour']([(x0+a*L, max(.002, b*R*1.04)) for a, b in ((0,.30),(.12,.82),(.40,1),(.72,.78),(1,.32))], mat, n=9, nom='x'); o.data = q.data; arme.bpy.data.objects.remove(q); return o
    def cable(pts, r, mat, rayons=None, nom='cable', cyc=False, res=16):
        s = {'brin': (1,0), 'montant': (2,0), 'bord tresse': (1,0), 'racine': (1,0), 'radicelle': (1,0), 'langue': (1,0), 'dent': (1,1), 'dent bas': (1,1), 'gencive': (2,0), 'crochet': (3,1), 'crete': (3,1), 'collerette': (3,1), 'arcade': (3,1)}.get(nom)
        if nom == 'tuyau': o = vx['cable'](pts, r, mat, rayons, nom, cyc, 9); o.data.bevel_resolution = 3; return o      # au premier plan du joueur : contour rond
        if not s: return f_cable(pts, r, mat, rayons, nom, cyc, res)
        o = vx['cable'](pts, r*(1.12 if s[1] == 0 else 1.04), mat, rayons, nom, cyc, s[0]); o.data.bevel_resolution = s[1]; return o
    def tour(prof, mat, pos=(0,0,0), axe='X', n=48, nom='tour', bev=0, ferme=False):
        if nom == 'tube': (a, R), (b, _) = prof; return vx['tour']([(a+(b-a)*i/8, R) for i in range(9)], mat, pos, axe, 20, nom, bev, ferme)
        if nom == 'goutte': return vx['tour'](list(prof)[:-1:5]+[prof[-1]], mat, pos, axe, 12, nom, bev, ferme)      # contour vu de pres
        if nom == 'acide ampoule': prof = [(a, b+.010) for a, b in prof]
        return f_tour(prof, mat, pos, axe, n, nom, bev, ferme)
    f_liquide = arme.liquide; arme.liquide = lambda prof, mat, niv: f_liquide(sans_pli(prof), mat, niv+HAUT)
    arme.corps, arme.touffe, arme.cable, arme.tour, arme.billes = corps, touffe, cable, tour, lambda l, m, nom, sub=2: f_billes(l, m, nom, 1)
NIVEAU, HAUT = .14, .16      # surface du liquide (scene) ; paroi peinte .16 plus haut dans le repere de la bouteille, soit .10 une fois reduite (le verre de Blender verdit aussi au dessus du liquide)
import bpy
@bpy.app.handlers.persistent
def une_face(*_):
    """Roblox ne dessine pas le dos des faces, Cycles si : sans cela le liquide cacherait la vipere dans les images de comparaison."""
    if os.path.basename(bpy.data.filepath) != 'roblox.blend': return
    for m in bpy.data.materials:
        if not (m.use_backface_culling and m.node_tree) or m.get('une_face'): continue
        t = m.node_tree; s = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL').inputs['Surface']; v = s.links[0].from_socket; x = t.nodes.new('ShaderNodeMixShader'); g = t.nodes.new('ShaderNodeNewGeometry'); t.links.new(g.outputs['Backfacing'], x.inputs[0]); t.links.new(v, x.inputs[1]); t.links.new(t.nodes.new('ShaderNodeBsdfTransparent').outputs[0], x.inputs[2]); t.links.new(x.outputs[0], s); m['une_face'] = 1
bpy.app.handlers.load_post.append(une_face)
def sans_pli(prof): return [p for i, p in enumerate(prof) if i == 0 or p[0] >= max(q[0] for q in prof[:i]) or p[0] > 1.2]      # le profil d'origine se replie un peu a mi-hauteur : fine ligne claire
def teinter(m, c, force=None):
    """Multiplie la couleur d'une matiere (et sa lumiere)."""
    t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED')
    for n in ('Base Color', 'Emission Color'):
        w = t.nodes.new('ShaderNodeMix'); w.data_type = 'RGBA'; w.blend_type = 'MULTIPLY'; w.inputs[0].default_value = 1; w.inputs[7].default_value = (*c, 1)
        if b.inputs[n].links: t.links.new(b.inputs[n].links[0].from_socket, w.inputs[6])
        else: w.inputs[6].default_value = b.inputs[n].default_value
        t.links.new(w.outputs[2], b.inputs[n])
    if force is not None: b.inputs['Emission Strength'].default_value = force
def avant_cuisson(H):
    """Le liquide de Blender est un volume : sa lumiere est peinte sur la paroi du fond, et ce qui trempe dedans prend sa couleur."""
    arme = sys.modules['arme']; m = H[1].material_slots[0].material; x = arme.liquide(sans_pli([(a+(.02 if a < .7 else -.02), max(.004, b-.028)) for a, b in arme.VERRE_EXT]), m, (arme.P0+arme.D0*.85).z+.33+HAUT); H[1].data = x.data; bpy.data.objects.remove(x); t = m.node_tree; s = next(n for n in t.nodes if n.type == 'OUTPUT_MATERIAL'); b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED')
    for l in list(s.inputs['Volume'].links): t.links.remove(l)
    g = t.nodes.new('ShaderNodeNewGeometry'); q = t.nodes.new('ShaderNodeTexNoise'); q.inputs['Scale'].default_value = 9; q.inputs['Detail'].default_value = 6; t.links.new(g.outputs['Position'], q.inputs['Vector'])
    r = t.nodes.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position, e[1].position = .36, .66; e[0].color = (.13,.28,.02,1); e[1].color = (.36,.62,.05,1); t.links.new(q.outputs[0], r.inputs[0])
    z = t.nodes.new('ShaderNodeSeparateXYZ'); k = t.nodes.new('ShaderNodeMapRange'); k.inputs['From Min'].default_value, k.inputs['From Max'].default_value = NIVEAU-.012, NIVEAU+.004; t.links.new(g.outputs['Position'], z.inputs[0]); t.links.new(z.outputs[2], k.inputs[0])
    w = t.nodes.new('ShaderNodeMix'); w.data_type = 'RGBA'; t.links.new(k.outputs[0], w.inputs[0]); t.links.new(r.outputs[0], w.inputs[6]); w.inputs[7].default_value = (.09,.19,.018,1); r = w.outputs[2]
    b.inputs['Transmission Weight'].default_value = 0; t.links.new(r, b.inputs['Base Color']); t.links.new(r, b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = .25; b.inputs['Roughness'].default_value = .4
    vus = set()
    for i, h in enumerate(H):
        if not 10 <= i <= 108: continue
        for m in (x.material for x in h.material_slots):
            if not m or m in vus: continue
            vus.add(m); t = m.node_tree; b = next((n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'), None)
            if not b: continue
            g = t.nodes.new('ShaderNodeNewGeometry'); x = t.nodes.new('ShaderNodeSeparateXYZ'); k = t.nodes.new('ShaderNodeMapRange'); k.inputs['From Min'].default_value, k.inputs['From Max'].default_value = NIVEAU+.004, NIVEAU-.03; t.links.new(g.outputs['Position'], x.inputs[0]); t.links.new(x.outputs[2], k.inputs[0])
            for n in ('Base Color', 'Emission Color'):
                w = t.nodes.new('ShaderNodeMix'); w.data_type = 'RGBA'; w.blend_type = 'MULTIPLY'; A, B, S = w.inputs[6], w.inputs[7], w.outputs[2]; B.default_value = (.88,.90,.42,1) if m.name.startswith('chair') else (.55,.70,.26,1); t.links.new(k.outputs[0], w.inputs[0])
                if b.inputs[n].links: t.links.new(b.inputs[n].links[0].from_socket, A)
                else: A.default_value = b.inputs[n].default_value
                t.links.new(S, b.inputs[n])
                if n == 'Base Color': S0 = S
            if m.name.startswith('iris'): continue
            z = t.nodes.new('ShaderNodeSeparateColor'); t.links.new(S0, z.inputs[0]); o = z.outputs[0]      # tout s'eclaire un peu de l'interieur, pour rester lisible : lumiere egale partout, couleur gardee
            for v in (z.outputs[1], z.outputs[2], .04): y = t.nodes.new('ShaderNodeMath'); y.operation = 'MAXIMUM'; t.links.new(o, y.inputs[0]); (t.links.new(v, y.inputs[1]) if hasattr(v, 'links') else setattr(y.inputs[1], 'default_value', v)); o = y.outputs[0]
            y = t.nodes.new('ShaderNodeMath'); y.operation = 'DIVIDE'; y.inputs[0].default_value = .25 if m.name.startswith('chair') else .10 if m.name.startswith('racine') else .15; t.links.new(o, y.inputs[1]); t.links.new(S0, b.inputs['Emission Color']); t.links.new(y.outputs[0], b.inputs['Emission Strength'])
    for m in {x.material for h in H for x in h.material_slots if x.material}:
        if m.name.startswith('acide ampoule'): teinter(m, (.55,.55,.55), 0)      # le verre des flechettes assombrissait ; sans lumiere, sinon retouches.py y peint un vert vif
        if m.name.startswith('acide liquide'): teinter(m, (.68,.78,.60))
        if m.name.startswith('laine rouge'): teinter(m, (.8,.8,.8))
    print('CTRL liquide peint, %d matieres trempees' % len(vus))