# Cote gauche (+Y) : c'est celui que le joueur voit. Les pieces posees seulement a droite (-Y) y sont recopiees.
# Pieces simples : miroir en Y. Pieces qui portent du texte (compteur, plaque) : demi-tour autour de Z, elles restent lisibles.
from gyro import *
from gyro import _ecrit

def boite_monde(o, dg):
    e = o.evaluated_get(dg); P = [o.matrix_world @ Vector(q) for q in e.bound_box]; return [min(p[i] for p in P) for i in range(3)], [max(p[i] for p in P) for i in range(3)]
def demi_tour(x): return Matrix.Translation((x,0,0)) @ Matrix.Rotation(pi,4,'Z') @ Matrix.Translation((-x,0,0))
def completer():
    sc = bpy.context.scene; bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); B = []
    for o in sc.objects:
        if o.type in ('MESH','CURVE','FONT'): lo, hi = boite_monde(o, dg); B.append((o, lo, hi, [(a+b)/2 for a, b in zip(lo,hi)], [b-a for a, b in zip(lo,hi)]))
    n = {}; S = Matrix.Diagonal((1,-1,1,1))
    for o, lo, hi, c, t in B:
        x, y, z = c; r = math.hypot(x-2.75, z-.10)
        if hi[1] > .03 or r < .94 or (r > 1.35 and x > 3.75 and abs(z-.05) < .62) or x > 5.6 or o.name.split('.')[0] in ('pointe','anneau','barbele'): continue          # piece centrale, noyau, tube, griffes, barbele (il fait deja le tour)
        if x < 1.62 and z < -2.72: continue                                                       # chainette : une seule, sous le talon
        if any(abs(p[3][0]-x)+abs(p[3][1]+y)+abs(p[3][2]-z) < .05 and sum(abs(a-b) for a, b in zip(p[4],t)) < .06 for p in B): continue          # existe deja a gauche
        T = demi_tour(4.16) if abs(x-4.16) < .36 and abs(z+1.02) < .17 and y < -.2 else demi_tour(2.75) if abs(x-2.75) < .5 and abs(z+1.125) < .13 and y < -.2 else S
        q = o.copy(); sc.collection.objects.link(q); q.matrix_world = T @ o.matrix_world; k = o.name.split('.')[0]; n[k] = n.get(k,0)+1
    for l in [l for l in sc.objects if l.type == 'LIGHT' and l.name.startswith('alerte')]: q = l.copy(); sc.collection.objects.link(q); q.matrix_world = S @ l.matrix_world
    t = _ecrit('58', (1.22,-.074,-3.44), .150, M['VIDE'], prof=.004); t.rotation_euler = (R90,0,pi)          # dos du jeton
    print('ARME cote gauche', sum(n.values()), n, flush=True)

def retourner():
    """Pour les vues de gauche : toute la scene en miroir devant le meme eclairage ; l'image est ensuite retournee."""
    S = Matrix.Diagonal((1,-1,1,1)); bpy.context.view_layer.update()
    for o in [o for o in bpy.context.scene.objects if o.parent is None]: o.matrix_world = S @ o.matrix_world
    bpy.context.view_layer.update()
def image_a_l_endroit(f):
    import numpy as np
    im = bpy.data.images.load(f, check_existing=False); w, h = im.size; a = np.empty(w*h*4, np.float32); im.pixels.foreach_get(a); im.pixels.foreach_set(a.reshape(h,w,4)[:,::-1].ravel()); im.filepath_raw = f; im.file_format = 'PNG'; im.save()
