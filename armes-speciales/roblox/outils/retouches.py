# Retouches des images cuites, sans recuire. Appele par assembler.py ; chaque retouche est notee dans <atlas>.json et n'est faite qu'une fois.
import bpy, os, json
import numpy as np
from cuisson import ecrire
def lire(f, srgb=False):
    i = bpy.data.images.load(f); i.colorspace_settings.name = 'Non-Color'; q = np.empty(len(i.pixels), np.float32); i.pixels.foreach_get(q); q = q.reshape(i.size[1], i.size[0], 4); bpy.data.images.remove(i)
    if srgb: c = q[..., :3]; q[..., :3] = np.where(c <= .04045, c/12.92, ((c+.055)/1.055)**2.4)
    return q
def lumiere(d, nom, J, alpha):
    """Roblox (doc de EmissiveMaskContent) : l'emission est multipliee par la ColorMap. Une fissure lumineuse peinte sur du noir s'eteindrait.
    Couleur sombre sous le masque : on y peint la teinte de la lumiere, et EmissiveTint devient blanc. Couleur deja claire : on corrige seulement teinte et force."""
    fc = os.path.join(d, nom+'_couleur.png'); c = lire(fc, True); m = lire(os.path.join(d, nom+'_lumiere.png'))[..., :3].max(-1); t = np.array(J['teinte'], np.float32); f = J['force']
    if m.sum() < 1e-3: return
    w = np.where(m > .25, m, 0) if (m > .25).any() else m; moy = (c[..., :3]*w[..., None]).sum((0, 1))/w.sum()
    fe = os.path.join(d, nom+'_emission.png')
    if os.path.exists(fe) and (moy.max() < .35 or alpha == 'alpha'): t = lire(fe, True)[..., :3]      # degrade de feu, filaments : chaque point garde sa couleur
    if moy.max() < .35 or alpha == 'alpha' and t.ndim == 3:
        k = np.clip(m*4*min(1, f*2), 0, 1)[..., None]; c[..., :3] = c[..., :3]*(1-k)+t*k; ecrire(c, fc, True, c[..., 3] if alpha else None); J['teinte'] = [1, 1, 1]; quoi = 'teinte peinte dans la couleur'
    else: v = t*f/np.maximum(moy, .08); J['force'] = float(v.max()); J['teinte'] = [float(x) for x in v/v.max()]; quoi = 'teinte et force corrigees'
    print('CTRL lumiere %-12s %s : force %.2f -> %.2f teinte %s couleur sous le masque %s' % (nom, quoi, f, J['force'], np.round(J['teinte'], 2), np.round(moy, 2)))
def demeler(d, nom, uv, nums, nu):
    """Tige peinte tres fine : l'usure metallique et la peinture se melangent dans un meme pixel et la peinture parait grise. On retrouve la peinture seule."""
    with bpy.data.libraries.load(uv) as (s, r): r.objects = ['atlas_'+nom]
    me = r.objects[0].data; num = me.attributes['num'].data; U = me.uv_layers[0].data; me.calc_loop_triangles(); fc, fm = (os.path.join(d, nom+x) for x in ('_couleur.png', '_metal.png')); c = lire(fc, True); m = lire(fm); N = c.shape[0]; M = np.zeros((N, N), bool)
    for t in me.loop_triangles:
        if num[t.polygon_index].value not in nums: continue
        a, b, e = (np.array(U[l].uv)*N for l in t.loops); lo = np.floor(np.minimum(np.minimum(a, b), e)).astype(int)-2; hi = np.ceil(np.maximum(np.maximum(a, b), e)).astype(int)+2; D = (b[0]-a[0])*(e[1]-a[1])-(b[1]-a[1])*(e[0]-a[0])
        if abs(D) < 1e-6: continue
        x, y = np.meshgrid(np.arange(lo[0], hi[0])+.5, np.arange(lo[1], hi[1])+.5); p = ((x-a[0])*(e[1]-a[1])-(y-a[1])*(e[0]-a[0]))/D; q = ((b[0]-a[0])*(y-a[1])-(b[1]-a[1])*(x-a[0]))/D; k = (p > -.1) & (q > -.1) & (p+q < 1.1)
        M[np.clip(y[k].astype(int), 0, N-1), np.clip(x[k].astype(int), 0, N-1)] = True
    av = c[M][:, :3].mean(0); mt = np.clip(m[M][:, :1], 0, .85); nu = np.array(nu, np.float32); peint = np.clip((c[M][:, :3]-mt*nu)/(1-mt), 0, 1); m2 = mt*.3; w = c[M]; w[:, :3] = peint*(1-m2)+nu*m2; c[M] = w; v = m[M]; v[:, :3] = m2; m[M] = v
    ecrire(c, fc, True); ecrire(m, fm); print('CTRL demeler %s : %d pixels, couleur %s -> %s' % (nom, M.sum(), np.round(av, 2), np.round(c[M][:, :3].mean(0), 2)))
def retoucher(dossier, R):
    d = os.path.join(dossier, 'textures')
    for nom in sorted({p['atlas'] for p in R.PIECES.values() if not p.get('uni') and not p.get('verre')}):
        fj = os.path.join(d, nom+'.json'); J = json.load(open(fj)); av = dict(J)
        if nom in getattr(R, 'DEMELER', {}) and not J.get('demele'): demeler(d, nom, os.path.join(dossier, 'uv', nom+'.blend'), *R.DEMELER[nom]); J['demele'] = True
        if 'lumiere' in J['cartes'] and not J.get('emission_roblox'): lumiere(d, nom, J, next((p['alpha'] for p in R.PIECES.values() if p['atlas'] == nom and p.get('alpha')), None)); J['emission_roblox'] = True
        if J != av: json.dump(J, open(fj, 'w'))
