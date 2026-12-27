# Prepare l'envoi d'une arme : un .fbx SANS images, la fiche manifeste.json/.luau et les images pretes, dedoublonnees. Tout en local.
#   blender -b --factory-startup --python-exit-code 1 --python manifeste.py -- roblox/58A-gyroscope [roblox/autre ...]
#   blender -b --factory-startup --python-exit-code 1 --python manifeste.py -- total          refait seulement le total et le menage
# Lit la recette, les textures et roblox.blend ; n'ecrit que dans roblox/import/. Peut etre relance autant de fois que voulu.
# Repere Roblox, relatif au centre de l'arme : X = -y (droite), Y = z (haut), Z = -x (la bouche regarde vers -Z). 1 unite Blender = 1 stud.
import bpy, sys, os, json, math, hashlib, zlib, struct, tempfile, time, re, glob
from concurrent.futures import ThreadPoolExecutor
import numpy as np
sys.dont_write_bytecode = True
ICI = os.path.dirname(os.path.abspath(__file__)); ROBLOX = os.path.dirname(ICI); sys.path.insert(0, os.path.join(ROBLOX, 'outils'))
from mathutils import Matrix, Vector
from alleger import charger_recette, verifier

IMAGES = os.path.join(ICI, 'images'); MAX_TRI = 20000; MAX_OCTETS = 20*1000*1000
GRIS = ('rugosite', 'metal', 'lumiere')          # Roblox : une seule voie, 8 bits
VERS_ROBLOX = Matrix(((0,-1,0,0), (0,0,1,0), (-1,0,0,0), (0,0,0,1)))
r5 = lambda v: [round(float(x), 5)+0. for x in v]

# ---------- fichiers ----------
def ecrire(chemin, octets):
    """Ecriture d'un seul coup : un autre programme ne lit jamais un fichier a moitie ecrit."""
    os.makedirs(os.path.dirname(chemin), exist_ok=True); t = '%s.%d.tmp' % (chemin, os.getpid())
    with open(t, 'wb') as f: f.write(octets)
    os.replace(t, chemin)
def ecrire_json(chemin, d): ecrire(chemin, json.dumps(d, ensure_ascii=False, indent=1).encode('utf8'))
def lire_png(chemin):
    """Octets d'un PNG complet : une cuisson peut etre en train de l'ecrire."""
    for _ in range(20):
        try:
            b = open(chemin, 'rb').read()
            if b[:8] == b'\x89PNG\r\n\x1a\n' and b[-8:-4] == b'IEND': return b
        except OSError: pass
        time.sleep(.5)
    raise RuntimeError('image illisible ou incomplete : '+chemin)
def pixels(octets, tmp):
    """Pixels 8 bits (h, l, voies), ligne du haut en premier."""
    f = os.path.join(tmp, hashlib.md5(octets).hexdigest()+'.png'); open(f, 'wb').write(octets); im = bpy.data.images.load(f); im.colorspace_settings.name = 'Non-Color'; im.alpha_mode = 'CHANNEL_PACKED'
    if octets[24] != 8: raise RuntimeError('image qui n est pas en 8 bits')
    voies = {0: 1, 2: 3, 4: 2, 6: 4}[octets[25]]; l, h = im.size; p = np.empty(l*h*im.channels, np.float32); im.pixels.foreach_get(p); bpy.data.images.remove(im); os.remove(f)
    return np.rint(p.reshape(h, l, -1)[::-1]*255).astype(np.uint8)[..., :max(3, voies)]
def png_gris(a):
    """PNG 8 bits a une voie, avec le meilleur filtre pour chaque ligne."""
    h, l = a.shape; x = a.astype(np.int16); g = np.zeros_like(x); g[:, 1:] = x[:, :-1]; u = np.zeros_like(x); u[1:] = x[:-1]; c = np.zeros_like(x); c[1:, 1:] = x[:-1, :-1]
    p = g+u-c; da, db, dc = abs(p-g), abs(p-u), abs(p-c); pa = np.where((da <= db) & (da <= dc), g, np.where(db <= dc, u, c))
    F = np.stack([x, x-g, x-u, x-(g+u)//2, x-pa]).astype(np.uint8); k = np.abs(F.astype(np.int8).astype(np.int16)).sum(2).argmin(0)
    d = b''.join(bytes([k[i]])+F[k[i], i].tobytes() for i in range(h)); m = lambda t, b: struct.pack('>I', len(b))+t+b+struct.pack('>I', zlib.crc32(t+b))
    return b'\x89PNG\r\n\x1a\n'+m(b'IHDR', struct.pack('>IIBBBBB', l, h, 8, 0, 0, 0, 0))+m(b'IDAT', zlib.compress(d, 9))+m(b'IEND', b'')
def lineaire(c): c = c.astype(np.float32)/255; return np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4)
def srgb(c): return [int(round(255*min(1, max(0, 12.92*x if x <= .0031308 else 1.055*x**(1/2.4)-.055)))) for x in c]

# ---------- images ----------
def preparer_atlas(d, code, nom, opaque, tmp, avertir):
    """Range les images d'un atlas dans import/images sous un nom qui contient leur empreinte. Rend la fiche de l'atlas."""
    T = os.path.join(d, 'textures'); infos = json.load(open(os.path.join(T, nom+'.json'))); fiche = dict(images={}, constantes={}); px = {}; tailles = set()
    def une(carte):
        b = lire_png(os.path.join(T, '%s_%s.png' % (nom, carte))); return carte, b
    for carte, b in map(une, infos['cartes']): px[carte] = (b, pixels(b, tmp))
    def ranger(carte):
        b, p = px[carte]
        if carte in GRIS:
            if int(np.abs(p[..., :3].astype(np.int16)-p[..., :1]).max()) > 1: avertir('%s_%s n est pas en gris : seule la voie rouge est gardee' % (nom, carte))
            q = p[..., 0]; brut = q.tobytes(); k = 1
        else: q = p; k = p.shape[2]; brut = p.tobytes()
        e = hashlib.sha256(('%dx%dx%d' % (p.shape[1], p.shape[0], k)).encode()+brut).hexdigest()[:12]; deja = glob.glob(os.path.join(IMAGES, '*_%s.png' % e)); f = deja[0] if deja else os.path.join(IMAGES, '%s_%s_%s_%s.png' % (code, nom, carte, e))
        if not deja:
            o = png_gris(q) if carte in GRIS else b
            if carte in GRIS: assert zlib.decompress(o[41:41+struct.unpack('>I', o[33:37])[0]])      # le fichier ecrit se relit
            ecrire(f, o)
        return carte, dict(empreinte=e, fichier=os.path.basename(f), taille=[p.shape[1], p.shape[0]], octets=os.path.getsize(f), octets_origine=len(b)), int(q.min()) if carte in GRIS and q.min() == q.max() else None
    with ThreadPoolExecutor(4) as x: R = list(x.map(ranger, px))
    for carte, i, c in R:
        fiche['images'][carte] = i; tailles.add(tuple(i['taille']))
        if c is not None: fiche['constantes'][carte] = c
    if len(tailles) > 1: avertir('%s : les images n ont pas toutes la meme taille' % nom)
    if max(max(t) for t in tailles) > 1024: avertir('%s : image de plus de 1024' % nom)
    coul = px['couleur'][1]
    if opaque and coul.shape[2] == 4 and coul[..., 3].min() < 255: avertir('%s : piece opaque avec de la transparence, la couleur du MeshPart se verra' % nom)
    if not opaque and coul.shape[2] < 4: avertir('%s : piece transparente sans voie alpha' % nom)
    if 'lumiere' in px:
        # Roblox : (eclairage + masque x force x teinte) x couleur. Blender ajoute l'emission sans la multiplier. On mesure la couleur sous la lumiere pour compenser.
        m = px['lumiere'][1][..., 0].astype(np.float32)/255; A = lineaire(coul[..., :3]); w = m/max(1e-6, float(m.sum())); moy = [float((A[..., k]*w).sum()) for k in range(3)]; t = infos.get('teinte', [1,1,1]); f = float(infos['force'])
        b = [f*t[k]/max(moy[k], .02) for k in range(3)]; s = max(b); lum = A.max(-1); sombre = float((w*(lum < .05)).sum())
        fait = bool(infos.get('emission_roblox'))      # retouches.py a deja corrige force et teinte : ne pas le refaire
        if fait: s, b = f, [f*x for x in t]
        fiche['emission'] = dict(dejaCorrigee=fait, force=round(f, 4), teinte=r5(t), couleurSousMasque=r5(moy), partSombre=round(sombre, 3), forceCompensee=round(s, 4), teinteCompensee=r5([x/max(s, 1e-9) for x in b]))
        if sombre > .5 and not fait: avertir('%s : %.0f %% de la lumiere tombe sur une couleur presque noire, Roblox l eteindra en partie (force x%.0f pour compenser)' % (nom, sombre*100, s/max(f, 1e-9)))
    return fiche

# ---------- forme ----------
def pour_roblox(o, centre):
    """Copie en repere Roblox, en triangles. Memes normales et meme decoupe que la cuisson ; sans triangles, Blender n'ecrit pas les tangentes."""
    me = o.data; me.calc_loop_triangles(); T = me.loop_triangles; n = len(T); tl = np.empty(n*3, np.int32); T.foreach_get('loops', tl); tv = np.empty(n*3, np.int32); T.foreach_get('vertices', tv)
    _, inv, nb = np.unique(np.sort(tv.reshape(-1, 3), 1), axis=0, return_inverse=True, return_counts=True); g = nb[inv.ravel()] != 2; doubles = int((~g).sum()); tl = tl.reshape(-1, 3)[g].ravel(); tv = tv.reshape(-1, 3)[g].ravel(); n = len(tv)//3      # deux triangles dos a dos sur les memes points : lame sans epaisseur, un importeur en jetterait un seul et ouvrirait la forme
    co = np.empty(len(me.vertices)*3, np.float32); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); uv = np.empty(len(me.loops)*2, np.float32); me.uv_layers[0].data.foreach_get('uv', uv); no = np.empty(len(me.loops)*3, np.float32); me.corner_normals.foreach_get('vector', no)
    tourne = lambda a: np.stack([-a[:, 1], a[:, 2], -a[:, 0]], 1); q = bpy.data.meshes.new(o.name); q.from_pydata(tourne(co).tolist(), [], tv.reshape(-1, 3).tolist()); assert len(q.polygons) == n
    q.uv_layers.new(name='UVMap').data.foreach_set('uv', uv.reshape(-1, 2)[tl].ravel()); q.polygons.foreach_set('use_smooth', [True]*n); q.update(); q.normals_split_custom_set(tourne(no.reshape(-1, 3))[tl].tolist())
    p = VERS_ROBLOX @ (o.matrix_world.translation-centre); P = tourne(co)[np.unique(tv)]+np.array(p); a, b = P.min(0), P.max(0); S = co[tv].reshape(-1, 3, 3); aire = np.linalg.norm(np.cross(S[:, 1]-S[:, 0], S[:, 2]-S[:, 0]), axis=1)/2
    return q, p, a, b, n, int((aire < 1e-10).sum()), doubles, uv
def relire_fbx(f, attendu, attaches):
    """Relit les nombres bruts du .fbx, comme le fera Roblox, et les compare a la fiche. Rend la liste des ecarts."""
    from io_scene_fbx import parse_fbx
    rac, _ = parse_fbx.parse(f); E = []; el = {e.id: e for e in rac.elems}; P = {p.props[0]: p.props[4:] for p in next(e for e in el[b'GlobalSettings'].elems if e.id == b'Properties70').elems}
    for k, v in ((b'UnitScaleFactor', 100.), (b'UpAxis', 1), (b'UpAxisSign', 1), (b'FrontAxis', 2), (b'FrontAxisSign', 1), (b'CoordAxis', 0), (b'CoordAxisSign', 1)):
        if abs(P[k][0]-v) > 1e-6: E.append('%s = %s au lieu de %s' % (k.decode(), P[k][0], v))
    M, G = {}, {}
    for o in el[b'Objects'].elems:
        nom = o.props[1].split(b'\x00')[0].decode() if len(o.props) > 1 and isinstance(o.props[1], bytes) else ''
        if o.id == b'Model':
            L = {p.props[0]: list(p.props[4:7]) for s in o.elems if s.id == b'Properties70' for p in s.elems if p.props[0].startswith(b'Lcl')}; M[o.props[0]] = (nom, L.get(b'Lcl Translation', [0,0,0]))
            if any(abs(x) > 1e-4 for x in L.get(b'Lcl Rotation', [0,0,0])): E.append(nom+' : tourne')
            if any(abs(x-1) > 1e-5 for x in L.get(b'Lcl Scaling', [1,1,1])): E.append(nom+' : echelle')
        if o.id == b'Geometry': s = {e.id: e for e in o.elems}; G[o.props[0]] = (np.array(s[b'Vertices'].props[0]).reshape(-1, 3), np.array(s[b'PolygonVertexIndex'].props[0]), b'LayerElementTangent' in s and b'LayerElementBinormal' in s, sum(e.id == b'LayerElementUV' for e in o.elems))
        if o.id in (b'Video', b'Texture'): E.append('image restee dans le fichier : '+nom)
    par = {}; geo = {}
    for c in el[b'Connections'].elems:
        a, b = c.props[1], c.props[2]
        if a in M and b in M: par[a] = b
        if a in G and b in M: geo[b] = G[a]
    vus = set()
    for i, (nom, t) in M.items():
        p = np.array(t, float); j = i
        while j in par: j = par[j]; p = p+np.array(M[j][1])
        if nom in vus: E.append(nom+' : en double')
        vus.add(nom)
        if nom in attendu:
            x = attendu[nom]; V, I, tan, nuv = geo[i]; n = int((I < 0).sum()); lo, hi = V[np.unique(np.where(I < 0, -I-1, I))].min(0)+p, V[np.unique(np.where(I < 0, -I-1, I))].max(0)+p
            if n != x['triangles'] or len(I) != 3*n: E.append('%s : %d triangles au lieu de %d' % (nom, n, x['triangles']))
            if np.abs(p-x['pivot']).max() > 1e-3: E.append('%s : pivot %s au lieu de %s' % (nom, r5(p), x['pivot']))
            if np.abs((lo+hi)/2-x['centre']).max() > 1e-3 or np.abs(hi-lo-x['taille']).max() > 1e-3: E.append(nom+' : place ou taille differente')
            if not tan: E.append(nom+' : pas de tangentes')
            if nuv != 1: E.append('%s : %d jeux d UV' % (nom, nuv))
        elif nom in attaches:
            if np.abs(p-attaches[nom]).max() > 1e-3: E.append(nom+' : point d attache deplace')
        elif nom != 'Arme': E.append('objet en trop : '+nom)
    return E+['absent : '+n for n in list(attendu)+list(attaches) if n not in vus]

def une_arme(d):
    t0 = time.time(); arme = os.path.basename(d); code = arme.split('-')[0]+('plus' if arme.endswith('-amelioree') else ''); R = charger_recette(d); fb = os.path.join(d, 'roblox.blend'); W = []; avertir = W.append; sortie = os.path.join(ICI, arme)
    if not os.path.exists(fb): print('CTRL %s : pas encore assemblee (roblox.blend absent)' % arme); return False
    try: verifier(d, R)
    except RuntimeError as e: avertir(str(e))
    vieux = [os.path.relpath(f, d) for f in [os.path.join(d, 'leger.blend')]+sorted(glob.glob(os.path.join(d, 'uv', '*.blend'))) if os.path.exists(f) and os.path.getmtime(f) > os.path.getmtime(fb)]
    if vieux: avertir('forme plus recente que roblox.blend, reassembler puis relancer : '+', '.join(vieux))
    bpy.ops.wm.open_mainfile(filepath=fb, load_ui=False); O = {o.name: o for o in bpy.data.objects}; manque = [n for n in R.PIECES if n not in O]; trop = [o.name for o in O.values() if o.type == 'MESH' and o.name not in R.PIECES]
    if manque or trop: raise RuntimeError('%s : roblox.blend ne suit plus la recette, reassembler. Absentes %s, en trop %s' % (arme, manque, trop))
    centre = O['Arme'].matrix_world.translation.copy(); pieces = {}; neufs = []; atlas = {}
    for nom, p in R.PIECES.items():
        q, pv, a, b, n, plats, doubles, uv = pour_roblox(O[nom], centre); neufs.append((nom, q, pv, p['atlas'])); mobile = bool(p.get('pivot'))
        x = dict(atlas=p['atlas'], type='verre' if p.get('verre') else 'uni' if p.get('uni') else 'alpha' if p.get('alpha') else 'texture', triangles=n, sommets=len(q.vertices), pivot=r5(pv), mobile=mobile, centre=r5((a+b)/2), taille=r5(b-a), doubleFace=bool(p.get('ouvert')))
        if x['type'] == 'uni': c, f, op = p['uni']; x['uni'] = dict(couleur=srgb(c), couleurLineaire=r5(c), force=f, transparence=round(1-op, 4))
        if x['type'] == 'verre': x['verre'] = dict(couleur=srgb((.10,.22,.30)), transparence=.90, rugosite=.06)      # memes valeurs que assembler.py
        if n > MAX_TRI: avertir('%s : %d triangles, limite %d' % (nom, n, MAX_TRI))
        if min(b-a) < .001: avertir(nom+' : epaisseur nulle')
        if plats: x['trianglesPlats'] = plats
        if doubles: x['trianglesDosADosEnleves'] = doubles
        if uv.min() < -1e-4 or uv.max() > 1.0001: avertir(nom+' : UV hors de 0-1')
        if mobile and (Vector(p['pivot'])-O[nom].matrix_world.translation).length > 1e-4: avertir(nom+' : pivot de la recette different de roblox.blend')
        pieces[nom] = x
        if x['type'] in ('texture', 'alpha'): atlas.setdefault(p['atlas'], set()).add(x['type'])
    attaches = {n: r5(VERS_ROBLOX @ (Vector(p)-centre)) for n, p in R.ATTACHES.items()}
    for n in attaches:
        if n+'_Att' not in O or (O[n+'_Att'].matrix_world.translation-Vector(R.ATTACHES[n])).length > 1e-4: avertir('point d attache %s different de roblox.blend' % n)
    with tempfile.TemporaryDirectory() as tmp:
        A = {n: preparer_atlas(d, code, n, 'texture' in t, tmp, avertir) for n, t in sorted(atlas.items())}
        # scene propre : une seule racine sans rotation, geometrie deja en repere Roblox
        for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
        for m in list(bpy.data.materials): bpy.data.materials.remove(m)
        sc = bpy.context.scene; sc.unit_settings.system = 'METRIC'; sc.unit_settings.scale_length = 1; rac = bpy.data.objects.new('Arme', None); sc.collection.objects.link(rac); mats = {}
        for nom, q, pv, a in neufs: q.name = nom; o = bpy.data.objects.new(nom, q); sc.collection.objects.link(o); o.parent = rac; o.location = pv; q.materials.append(mats.setdefault(a, bpy.data.materials.get(a) or bpy.data.materials.new(a)))
        for n, p in attaches.items(): e = bpy.data.objects.new(n+'_Att', None); sc.collection.objects.link(e); e.parent = rac; e.location = p
        bpy.context.view_layer.update(); f = os.path.join(tmp, arme+'.fbx')
        bpy.ops.export_scene.fbx(filepath=f, use_tspace=True, path_mode='STRIP', embed_textures=False, object_types={'MESH','EMPTY'}, axis_forward='-Z', axis_up='Y', use_space_transform=False, apply_scale_options='FBX_SCALE_UNITS', add_leaf_bones=False, bake_anim=False)
        ecarts = relire_fbx(f, pieces, {n+'_Att': p for n, p in attaches.items()})
        if ecarts: raise RuntimeError('%s : le .fbx ecrit ne correspond pas a la fiche\n  ' % arme+'\n  '.join(ecarts))
        octets = open(f, 'rb').read()
    if len(octets) > MAX_OCTETS: avertir('.fbx de plus de 20 Mo')
    groupes = {}
    for n, x in pieces.items():
        if x['mobile']: groupes.setdefault(tuple(x['pivot']), []).append(n)
    a, b = np.min([np.array(x['centre'])-np.array(x['taille'])/2 for x in pieces.values()], 0), np.max([np.array(x['centre'])+np.array(x['taille'])/2 for x in pieces.values()], 0)
    fiche = dict(version=1, arme=arme, repere='studs, relatif au centre de l arme : X droite, Y haut, bouche vers -Z', dimensions=r5(b-a), triangles=sum(x['triangles'] for x in pieces.values()), fbx=dict(fichier=arme+'.fbx', octets=len(octets)),
        pieces=pieces, memePivot=[g for g in groupes.values() if len(g) > 1], attaches=attaches, atlas=A, avertissements=W)
    ecrire(os.path.join(sortie, arme+'.fbx'), octets); ecrire_json(os.path.join(sortie, 'manifeste.json'), fiche); j = json.dumps(fiche, ensure_ascii=False, separators=(',', ':')); assert ']==]' not in j
    ecrire(os.path.join(sortie, 'manifeste.luau'), ('-- ecrit par manifeste.py, ne pas modifier\nreturn game:GetService("HttpService"):JSONDecode([==[%s]==])\n' % j).encode('utf8'))
    im = {i['empreinte']: i for x in A.values() for i in x['images'].values()}
    print('CTRL %-24s %2d pieces (%d mobiles) %6d tri  fbx %.2f Mo  %d images %.1f Mo  %s studs  relecture ok  %.0f s' % (arme, len(pieces), sum(x['mobile'] for x in pieces.values()), fiche['triangles'], len(octets)/1e6, len(im), sum(i['octets'] for i in im.values())/1e6, 'x'.join('%.2f' % v for v in fiche['dimensions']), time.time()-t0))
    for w in W: print('CTRL   ATTENTION', w)
    return True

def total():
    """Refait la liste commune a partir de toutes les fiches ; enleve de import/images les images que plus aucune fiche ne cite ; garde les numeros Roblox deja notes."""
    M = [json.load(open(f, encoding='utf8')) for f in sorted(glob.glob(os.path.join(ICI, '*', 'manifeste.json')))]; im = {}; armes = {}
    for m in M:
        v = {i['empreinte']: i for a in m['atlas'].values() for i in a['images'].values()}; neuves = [e for e in v if e not in im]
        armes[m['arme']] = dict(modele=m['fbx'], images=len(v), images_octets=sum(i['octets'] for i in v.values()), images_nouvelles=len(neuves), images_nouvelles_octets=sum(v[e]['octets'] for e in neuves), triangles=m['triangles'], pieces=len(m['pieces']), avertissements=m['avertissements'])
        for e, i in v.items(): im.setdefault(e, dict(fichier=i['fichier'], octets=i['octets'], taille=i['taille'], armes=[]))['armes'].append(m['arme'])
    garde = {i['fichier'] for i in im.values()}; vides = [f for f in os.listdir(IMAGES) if f not in garde and re.fullmatch(r'\w+_[0-9a-f]{12}\.png', f)] if os.path.isdir(IMAGES) else []
    for f in vides: os.remove(os.path.join(IMAGES, f))
    absentes = [f for f in garde if not os.path.exists(os.path.join(IMAGES, f))]
    if absentes: raise RuntimeError('images absentes, relancer les armes : '+', '.join(absentes))
    fi = os.path.join(ICI, 'identifiants.luau'); connus = dict(re.findall(r'\["([0-9a-f]{12})"\]\s*=\s*(\d+)', open(fi, encoding='utf8').read())) if os.path.exists(fi) else {}
    L = ['--!strict', '-- numero Roblox de chaque image, par empreinte. 0 = pas encore envoyee. Les numeros notes ici sont gardes quand manifeste.py est relance.', 'local identifiants: { [string]: number } = {']+['\t["%s"] = %s, -- %s' % (e, connus.get(e, '0'), i['fichier']) for e, i in sorted(im.items(), key=lambda x: x[1]['fichier'])]
    L += ['\t["%s"] = %s, -- ancienne image, plus utilisee' % (e, n) for e, n in sorted(connus.items()) if e not in im and n != '0']+['}', 'return identifiants', '']; ecrire(fi, '\n'.join(L).encode('utf8'))
    T = dict(modeles=len(M), modeles_octets=sum(m['fbx']['octets'] for m in M), images=len(im), images_octets=sum(i['octets'] for i in im.values()), plus_gros_fichier=max([i['octets'] for i in im.values()]+[m['fbx']['octets'] for m in M]+[0]), deja_envoyees=sum(connus.get(e, '0') != '0' for e in im))
    ecrire_json(os.path.join(ICI, 'total.json'), dict(total=T, armes=armes, images=im)); print('CTRL TOTAL %d modeles %.1f Mo, %d images %.1f Mo, plus gros fichier %.2f Mo, %d image(s) perimee(s) enlevee(s)' % (T['modeles'], T['modeles_octets']/1e6, T['images'], T['images_octets']/1e6, T['plus_gros_fichier']/1e6, len(vides)))

if __name__ == '__main__':
    for x in sys.argv[sys.argv.index('--')+1:]:
        if x != 'total': une_arme(os.path.abspath(x))
    total()
