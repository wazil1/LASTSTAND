"""Ajout de scripts dans les classes binaires existantes, sans réexporter les cartes."""
import struct,uuid

from avion148 import build

def u(n): return struct.pack('<I',n)
def string(s):
    b=s.encode()
    return u(len(b))+b

def interlace(rows):
    return b''.join(map(bytes,zip(*rows)))

def refs(values):
    return interlace([((d<<1)^(d>>31)).to_bytes(4,'big') for d in
        (x-y for x,y in zip(values,[0]+values))])

def ajouter(data, scripts):
    data=bytes(data)
    chunks=[]
    i=32
    names,parents,classes={}, {}, {}
    while i<len(data):
        tag,c,n,r=struct.unpack_from('<4sIII',data,i)
        chunk=data[i:i+16+(c or n)]
        i+=len(chunk)
        d=chunk[16:]
        if tag in (b'INST',b'PROP',b'PRNT'):
            if c: d=build.lz.decompress(d,n)
            if tag==b'PRNT':
                count=struct.unpack_from('<I',d,1)[0]
                read=build.env['refs']
                parents=dict(zip(read(d[5:5+4*count],count),read(d[5+4*count:],count)))
            else:
                cls,k=struct.unpack_from('<II',d)
                key=d[8:8+k].decode()
                v=d[9+k:]
                if tag==b'INST':
                    count=struct.unpack_from('<I',v)[0]
                    classes[cls]=(key,list(build.env['refs'](v[4:4+4*count],count)))
                elif key=='Name':
                    ids=classes[cls][1]
                    names.update(zip(ids,build.env['strs'](v,len(ids))))
        chunks.append((tag,chunk,d))
    def path(i):
        return (path(parents[i])+'/'+names[i]).strip('/') if i in names else ''
    lookup={path(i):i for i in names}
    start=max(parents)+1
    additions={}
    newparents={}
    for i,(p,(kind,src)) in enumerate(scripts.items(),start):
        folder,name=p.rsplit('/',1)
        assert p not in lookup
        newparents[i]=lookup[folder]
        lookup[p]=i
        additions.setdefault(kind,[]).append((i,name,src))
    out=bytearray(data[:32])
    assert len(parents)==struct.unpack_from('<I',data,20)[0]
    out[20:24]=u(len(parents)+len(scripts))
    for tag,chunk,d in chunks:
        if tag==b'PRNT':
            order=list(reversed(newparents))+list(parents)
            parents.update(newparents)
            d=d[:1]+u(len(order))+refs(order)+refs([parents[i] for i in order])
        elif tag in (b'INST',b'PROP'):
            cls,k=struct.unpack_from('<II',d)
            kind,ids=classes[cls]
            if kind not in additions:
                out+=chunk
                continue
            rows=additions[kind]
            if tag==b'INST':
                assert d[8+k]==0
                d=d[:9+k]+u(len(ids)+len(rows))+refs(ids+[i for i,_,_ in rows])
            else:
                key=d[8:8+k].decode()
                t=d[8+k]
                if t==1:
                    for i,name,src in rows:
                        guid='{'+str(uuid.uuid5(uuid.NAMESPACE_URL,'laststand/speciales/'+str(i)))+'}'
                        d+=string({'Name':name,'Source':src,'ScriptGuid':guid}.get(key,''))
                elif t==2: d+=bytes(len(rows))
                else:
                    width={31:16,33:8,18:4,27:8,28:4}[t]
                    old=d[9+k:]
                    assert len(old)==len(ids)*width
                    extra=[uuid.uuid5(uuid.NAMESPACE_URL,'ls90/'+str(i)).bytes if key=='UniqueId'
                           else old[::len(ids)] for i,_,_ in rows]
                    d=d[:9+k]+b''.join(old[j*len(ids):(j+1)*len(ids)]+bytes(col) for j,col in enumerate(zip(*extra)))
        else:
            out+=chunk
            continue
        raw=build.lz.compress(d,store_size=False)
        out+=struct.pack('<4sIII',tag,len(raw),len(d),0)+raw
    return out
