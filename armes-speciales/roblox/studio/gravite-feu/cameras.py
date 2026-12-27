# Cameras Blender (cadrer de commun/pieces.py) recalculees depuis le .glb, puis converties vers Roblox. Sans Blender.
import json, struct, sys, os, math
import numpy as np
def points(f):
    b=open(f,'rb').read(); n=struct.unpack('<I',b[12:16])[0]; j=json.loads(b[20:20+n]); B=b[28+n:]; P=[]
    def mat(o):
        if 'matrix' in o: return np.array(o['matrix'],float).reshape(4,4).T
        T=np.eye(4); T[:3,3]=o.get('translation',[0,0,0]); x,y,z,w=o.get('rotation',[0,0,0,1]); R=np.array([[1-2*(y*y+z*z),2*(x*y-z*w),2*(x*z+y*w)],[2*(x*y+z*w),1-2*(x*x+z*z),2*(y*z-x*w)],[2*(x*z-y*w),2*(y*z+x*w),1-2*(x*x+y*y)]]); M=np.eye(4); M[:3,:3]=R@np.diag(o.get('scale',[1,1,1])); return T@M
    def va(i,M):
        o=j['nodes'][i]; M=M@mat(o)
        if 'mesh' in o:
            for p in j['meshes'][o['mesh']]['primitives']:
                a=j['accessors'][p['attributes']['POSITION']]; v=j['bufferViews'][a['bufferView']]; s=v.get('byteStride',12); d=v.get('byteOffset',0)+a.get('byteOffset',0)
                q=np.ndarray((a['count'],3),'<f4',B,d,(s,4)).astype(float); P.append(q@M[:3,:3].T+M[:3,3])
        for k in o.get('children',[]): va(k,M)
    for i in j['scenes'][0]['nodes']: va(i,np.eye(4))
    return np.concatenate(P)
def rot(d):   # (-d).to_track_quat('-Z','Y')
    w=-d/np.linalg.norm(d); u=np.cross(w,[0,0,1]); u/=np.linalg.norm(u); return u,np.cross(u,w),w
def cadrer(pts,d,marge=.90):
    c=(pts.min(0)+pts.max(0))/2; d=np.array(d,float); d=d/np.linalg.norm(d)*16
    for _ in range(5):
        u,v,w=rot(d); q=pts-(c+d); X=q@u/(q@w); Y=q@v/(q@w); c=c+u*(X.max()+X.min())/2*16+v*(Y.max()+Y.min())/2*16
    k=max((X.max()-X.min())/2/marge,(Y.max()-Y.min())/2*16/9/.72); return c,c+d,18/k
R=sys.argv[1]
for a in ('58A-gyroscope-amelioree','57B-chalumeau'):
    P=points(os.path.join(R,a,a+'.glb')); m=json.load(open(os.path.join(R,'import',a,'manifeste.json'),encoding='utf8')); cam=json.load(open(os.path.join(R,a,'camera.json')))
    print('==',a,'bornes brutes',P.min(0).round(3),P.max(0).round(3))
    # repere du glb : retrouve en comparant aux dimensions ; assembler.py exporte deja en repere Roblox X=-y Y=z Z=-x
    D=np.array(m['dimensions']); c=(P.min(0)+P.max(0))/2; print('dims',(P.max(0)-P.min(0)).round(4),D)
    piv=(np.array([2.75,0,.10]),np.array(m['attaches']['TrouNoir'])) if a[0:3]=='58A' else (np.array([6.02,0,.27]),np.array(m['attaches']['Bouche']))
    b,r=piv; C=np.array([b[0]+r[2], b[1]+r[0], b[2]-r[1]]); print('centre Blender',C.round(5))
    Q=P-c; B=np.stack([C[0]-Q[:,2], C[1]-Q[:,0], C[2]+Q[:,1]],1)   # vers Blender
    ro=lambda p:[round(float(x),4) for x in (-(p[1]-C[1]), p[2]-C[2]+100, -(p[0]-C[0]))]
    d0=(5.0,-12.5,2.3) if a[:3]=='58A' else (4.2,-12.5,2.0)
    ci,ca,f=cadrer(B,d0); print('controle : calcule',ci.round(3),ca.round(3),round(f,2),' camera.json',np.round(cam['cible'],3),np.round(cam['cam'],3),round(cam['focale'],2))
    print('droite cam',ro(cam['cam']),'vise',ro(cam['cible']),'focale',round(cam['focale'],2))
    if a[:3]=='58A':
        mi=B*[1,-1,1]
        for n,d,z in (('gauche',d0,1),('joueur',(-10,-6.2,4.6),1.2)):
            ci,ca,f=cadrer(mi,d); s=np.array([1,-1,1]); print(n,'cam',ro(ca*s),'vise',ro(ci*s),'focale',round(f*z,2))
    else:
        ci=np.array(cam['cible']); L=np.linalg.norm(np.array(cam['cam'])-ci); v=np.array((-9,8,4.5)); v=v/np.linalg.norm(v); print('gauche cam',ro(ci+v*L),'vise',ro(ci),'focale',round(cam['focale']*.92,2)); print('joueur cam',ro((-1.5,1.35,1.75)),'vise',ro((6.0,.10,-.10)),'focale 26')
