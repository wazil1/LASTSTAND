# Refait cadrer() de Blender dans le repere Roblox (X=-y, Y=z, Z=-x, relatif au centre), sur les points du .glb. Sort camera et focale par vue.
import json, struct, sys, numpy as np
def points(f):
    b = open(f,'rb').read(); n = struct.unpack('<I', b[12:16])[0]; j = json.loads(b[20:20+n]); o = 20+n; bin_ = b[o+8:]
    def acc(i):
        a = j['accessors'][i]; v = j['bufferViews'][a['bufferView']]; s = v.get('byteStride',12); p = v.get('byteOffset',0)+a.get('byteOffset',0)
        return np.ndarray((a['count'],3), '<f4', bin_, p, (s,4)).copy()
    def mat(n):
        if 'matrix' in n: return np.array(n['matrix']).reshape(4,4).T
        x,y,z,w = n.get('rotation',[0,0,0,1]); R = np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]])
        M = np.eye(4); M[:3,:3] = R*np.array(n.get('scale',[1,1,1])); M[:3,3] = n.get('translation',[0,0,0]); return M
    P = []
    def va(i, T):
        n = j['nodes'][i]; T = T@mat(n)
        if 'mesh' in n:
            for p in j['meshes'][n['mesh']]['primitives']: q = acc(p['attributes']['POSITION']); P.append(q@T[:3,:3].T+T[:3,3])
        for c in n.get('children',[]): va(c, T)
    for r in j['scenes'][j.get('scene',0)]['nodes']: va(r, np.eye(4))
    return np.concatenate(P)
def cadrer(P, d, marge=.9):
    d = np.array(d,float); d = d/np.linalg.norm(d)*16; c = (P.min(0)+P.max(0))/2; w = -d/16; u = np.cross(w,[0,1,0]); u /= np.linalg.norm(u); v = np.cross(u,w)
    for _ in range(5):
        q = P-(c+d); z = q@w; X = q@u/z; Y = q@v/z; c = c+u*(X.max()+X.min())/2*16+v*(Y.max()+Y.min())/2*16
    k = max((X.max()-X.min())/2/marge, (Y.max()-Y.min())/2*16/9/.72); return c, c+d, 18/k
ARMES = {'54C-azote': ((5.9,-12.2,2.3), (4.17278,-.01484,-.46212), 1), '54B-croc': ((5,-12.5,2.3), (3.92665,0,-.6072), 1.25)}
for a,(D,C,z) in ARMES.items():
    P = points('roblox/%s/%s.glb' % (a,a)); lo, hi = P.min(0), P.max(0); print(a, 'boite', np.round(lo,3), np.round(hi,3)); P = P-(lo+hi)/2
    j = json.load(open('roblox/%s/camera.json' % a)); r = lambda p: np.array([-(p[1]-C[1]), p[2]-C[2], -(p[0]-C[0])]); print('  droite json ', np.round(r(j['cible']),3), np.round(r(j['cam']),3), round(j['focale'],2))
    for v,d,k in (('droite',(D[0],D[1],D[2]),1),('gauche',(D[0],-D[1],D[2]),1),('joueur',(-10,6.2,4.6),z)):
        c, cam, f = cadrer(P, (-d[1], d[2], -d[0])); print('  %-7s cible' % v, np.round(c,3).tolist(), 'cam', np.round(cam,3).tolist(), 'focale', round(f*k,2))
