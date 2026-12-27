# Cuisson detaille -> leger pour Roblox. Commun aux 7 armes.
#   cuire(leger, [objets detailles], dossier, nom, taille)          un seul modele leger
#   cuire_atlas([(leger, [detailles], cage), ...], dossier, nom, taille)   plusieurs morceaux sur les memes images
# Le modele detaille n'est jamais modifie : ses matieres sont copiees le temps de la cuisson, puis remises.
# Chaque Principled est remplace par une emission qui montre une seule de ses entrees. Les melanges de matieres
# (givre pose par dessus, par exemple) restent donc justes, et un metal ne sort pas noir.
import bpy, os
import numpy as np

CARTES = {'couleur': 'Base Color', 'rugosite': 'Roughness', 'metal': 'Metallic', 'transmission': 'Transmission Weight', 'lumiere': 'Emission Color', 'alpha': 'Alpha'}

def carte_graphique():
    pr = bpy.context.preferences.addons['cycles'].preferences
    for t in ('OPTIX', 'CUDA'):
        try:
            pr.compute_device_type = t; pr.get_devices()
            for d in pr.devices: d.use = d.type == t
            if any(d.use for d in pr.devices): bpy.context.scene.cycles.device = 'GPU'; return t
        except Exception as e: print('INFO', t, e)
    return 'CPU'
def _montrer(mat, entree):
    t = mat.node_tree
    for n in t.nodes:      # verre et glace : sans cela, la cuisson voit a travers et peint ce qu'il y a derriere
        if n.type == 'OUTPUT_MATERIAL': [t.links.remove(l) for l in list(n.inputs['Volume'].links)]
    for p in [n for n in t.nodes if n.type == 'BSDF_PRINCIPLED']:
        e = t.nodes.new('ShaderNodeEmission'); s = p.inputs[entree]
        if s.is_linked: t.links.new(s.links[0].from_socket, e.inputs['Color'])
        else:
            v = s.default_value; e.inputs['Color'].default_value = tuple(v) if hasattr(v, '__len__') else (v, v, v, 1)
        if entree == 'Emission Color':
            f = p.inputs['Emission Strength']
            if f.is_linked: t.links.new(f.links[0].from_socket, e.inputs['Strength'])
            else: e.inputs['Strength'].default_value = f.default_value
        for l in list(p.outputs[0].links): t.links.new(e.outputs[0], l.to_socket)

def etaler(px, n=24, fond=(0, 0, 0)):
    """Prolonge les couleurs autour des morceaux d'UV et bouche les trous (alpha = 0)."""
    c = px[..., :3].copy(); m = px[..., 3] > .5; c[~m] = 0; m0 = m.copy()
    for _ in range(n):
        if m.all(): break
        s = np.zeros_like(c); k = np.zeros(m.shape, np.float32)
        for dy, dx in ((0,1),(0,-1),(1,0),(-1,0)): s += np.roll(c, (dy,dx), (0,1)); k += np.roll(m, (dy,dx), (0,1))
        v = (~m) & (k > 0); c[v] = s[v]/k[v][:, None]; m = m | v
    c[~m] = fond; px = px.copy(); px[..., :3] = c; px[..., 3] = 1; return px, m0
def redresser(px):
    """Certaines pieces d'origine ont des faces a l'envers (invisible dans Blender) : leur normale rentre dans la surface, on la retourne."""
    v = px[..., :3]*2-1; m = v[..., 2] < -.05; v[m] *= -1; px = px.copy(); px[..., :3] = np.where(m[..., None], v*.5+.5, px[..., :3]); return px, float(m.mean())
def ecrire(px, chemin, couleur=False, alpha=None):
    """px lineaire (n, n, 3 ou 4) -> PNG 8 bits ; couleur : encodee en sRGB."""
    n = px.shape[0]; q = np.ones((n, n, 4), np.float32); q[..., :3] = np.clip(px[..., :3], 0, 1)
    if couleur: c = q[..., :3]; q[..., :3] = np.where(c <= .0031308, c*12.92, 1.055*np.maximum(c, 1e-9)**(1/2.4)-.055)
    if alpha is not None: q[..., 3] = np.clip(alpha, 0, 1)
    s = bpy.data.images.new('png', n, n, alpha=alpha is not None, is_data=True); s.alpha_mode = 'CHANNEL_PACKED'; s.pixels.foreach_set(q.ravel()); s.filepath_raw = chemin; s.file_format = 'PNG'; s.save(); bpy.data.images.remove(s)

def griser(px):
    """Roblox : EmissiveMask est en gris, avec UNE teinte (EmissiveTint). Rend (masque gris, teinte moyenne) ; les zones tres vives ne comptent pas plus, sinon la teinte palit."""
    c = np.clip(px[..., :3], 0, None); m = c.max(-1); v = m > .04*m.max(); t = (c[v]/m[v][:, None]).mean(0) if v.any() else c.sum((0,1)); t = t/max(1e-9, float(t.max())); q = px.copy(); q[..., :3] = m[..., None]; return q, [float(x) for x in t]
GLACE = (.40, .70, .95)
def translucide(couleur, t, k=.72, sombre=1.):
    """Roblox n'a pas de refraction : la ou la glace laissait passer la lumiere, on baisse l'alpha et on bleuit."""
    t = np.clip(t, 0, 1)[..., None]; c = couleur.copy(); c[..., :3] *= 1-t*(1-np.array(GLACE, np.float32)*sombre); return c, 1-k*t[..., 0]
def cuire_atlas(passes, dossier, nom, taille=1024, ech=16, cartes=('couleur', 'normale', 'rugosite', 'metal', 'lumiere'), opacite=None, retouche=None, cacher=None):
    """opacite=True : la transmission devient alpha et teinte (glace). cacher={leger: [objets]} : absents pendant la cuisson de ce morceau."""
    for l, _, _ in passes:
        if not l.data.uv_layers: raise RuntimeError('pas d UV : ' + l.name)
    os.makedirs(dossier, exist_ok=True); sc = bpy.context.scene; sc.render.engine = 'CYCLES'; sc.cycles.samples = ech; sc.cycles.use_denoising = False; sc.cycles.use_adaptive_sampling = False
    b = sc.render.bake; b.use_selected_to_active = True; b.margin = 0; b.use_clear = False; b.use_cage = False
    b.normal_space = 'TANGENT'; b.normal_r, b.normal_g, b.normal_b = 'POS_X', 'POS_Y', 'POS_Z'      # OpenGL, comme Roblox
    cible = bpy.data.materials.new('cible'); cible.use_nodes = True; nd = cible.node_tree.nodes.new('ShaderNodeTexImage'); cible.node_tree.nodes.active = nd; anciens = []
    for l, _, _ in passes:
        anciens.append((l, list(l.data.materials), l.visible_shadow)); l.visible_shadow = False; l.data.materials.clear(); l.data.materials.append(cible)      # sans ombre : sinon le leger noircit les creux
    bruts = {}; r = {}; vus = [o for _, D, _ in passes for o in D]
    try:
        for c in tuple(cartes)+(('alpha',) if opacite == 'alpha' else ('transmission',) if opacite else ()):
            im = bpy.data.images.new(nom+'_'+c, taille, taille, alpha=True, float_buffer=True, is_data=True); im.pixels.foreach_set(np.zeros(taille*taille*4, np.float32)); im.update(); nd.image = im; rem = {}; places = []
            try:
                if c != 'normale':
                    for o in vus:
                        for s in o.material_slots:
                            if not s.material or s.material in rem.values(): continue      # deux objets, un seul maillage : deja remplace
                            if s.material not in rem: rem[s.material] = s.material.copy(); _montrer(rem[s.material], CARTES[c])
                            places.append((s, s.material)); s.material = rem[s.material]
                for l, D, cage in passes:
                    b.cage_extrusion = cage; b.max_ray_distance = cage*2.5
                    for o in list(bpy.context.selected_objects): o.select_set(False)
                    for o in D: o.select_set(True)
                    l.select_set(True); bpy.context.view_layer.objects.active = l
                    hors = [o for o in (cacher or {}).get(l, ()) if not o.hide_render]
                    for o in hors: o.hide_render = True
                    bpy.ops.object.bake(type='NORMAL' if c == 'normale' else 'EMIT')
                    for o in hors: o.hide_render = False
            finally:
                for s, m in places: s.material = m
                for m in rem.values(): bpy.data.materials.remove(m)
            px = np.empty(taille*taille*4, np.float32); im.pixels.foreach_get(px); bpy.data.images.remove(im); px = px.reshape(taille, taille, 4)
            if c == 'normale': pl = px[..., 3] > .5; q_, _ = redresser(px); px = np.where(pl[..., None], q_, px)
            bruts[c], plein = etaler(px, fond=(.5,.5,1) if c == 'normale' else (0,0,0)); r['rempli'] = float(plein.mean())
        for c in cartes:
            px = bruts[c]; f = os.path.join(dossier, nom+'_'+c+'.png')
            if c == 'lumiere':      # masque de 0 a 1 ; la force part dans SurfaceAppearance.EmissiveStrength
                m = float(np.percentile(px[..., :3].max(-1), 99.8)); r['force'] = m*(retouche or {}).get('force', 1)
                if m < .02: continue
                k = px[..., :3].max(-1, keepdims=True); ecrire(np.where(k > 1e-4, px[..., :3]/np.maximum(k, 1e-4), 0), os.path.join(dossier, nom+'_emission.png'), True)      # couleur de la lumiere, point par point : lue par retouches.py, pas envoyee
                px = px/m; px, r['teinte'] = griser(px)
            al = None
            if c == 'couleur' and opacite == 'alpha':
                al = bruts['alpha'][..., 0]; e = bruts['lumiere'][..., :3] if 'lumiere' in bruts else np.zeros_like(px[..., :3]); k = e.max(-1, keepdims=True)
                px = px.copy(); px[..., :3] = np.where((px[..., :3].max(-1, keepdims=True) < .02) & (k > .02), e/np.maximum(k, 1e-6), px[..., :3])      # matiere noire qui eclaire : sa couleur va dans l'image de couleur
            elif c == 'couleur' and opacite: px, al = translucide(px, bruts['transmission'][..., 0], *((.72,) if opacite is True else opacite if isinstance(opacite, tuple) else (opacite,)))
            if c == 'couleur' and retouche: px = px.copy(); px[..., :3] *= retouche.get('couleur', 1)      # reglage a la main, note dans la recette
            ecrire(px, f, c == 'couleur', al); r[c] = f
    finally:
        for l, m, v in anciens: l.data.materials.clear(); [l.data.materials.append(x) for x in m]; l.visible_shadow = v
        bpy.data.materials.remove(cible)
    return r
def cuire(leger, detailles, dossier, nom, taille=1024, ech=16, cage=.03, **k): return cuire_atlas([(leger, detailles, cage)], dossier, nom, taille, ech, **k)
