# Liste les morceaux d'une arme : numero de creation, nom, matiere, triangles, boite. Aucun rendu.
#   blender -b --factory-startup --python mesurer.py -- armes/52A-patin p52A 585 sortie.txt     (resume a l'ecran, detail dans le fichier)
import bpy, sys, os
sys.dont_write_bytecode = True; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, ICI)
from types import SimpleNamespace as NS
from alleger import charger_arme, construire, visibles
a = sys.argv[sys.argv.index('--')+1:]; arme = charger_arme(NS(ARME=a[0])); construire(arme, a[1], int(a[2])); dg = bpy.context.evaluated_depsgraph_get(); S = {}; L = []; H = visibles()
for k, o in enumerate(H):
    e = o.evaluated_get(dg); m = e.to_mesh(); m.calc_loop_triangles(); n = len(m.loop_triangles); P = [o.matrix_world@v.co for v in m.vertices] or [o.matrix_world.translation]; lo, hi = ([f(p[i] for p in P) for i in range(3)] for f in (min, max)); e.to_mesh_clear()
    mat = o.material_slots[0].material.name if o.material_slots and o.material_slots[0].material else '-'; g = (o.name.split('.')[0], mat); s = S.setdefault(g, [0, 0, 9, -9, k, k]); s[0] += 1; s[1] += n; s[2] = min(s[2], lo[0]); s[3] = max(s[3], hi[0]); s[5] = k
    L.append('%3d %-22s %-18s %6d  x %.2f..%.2f y %.2f..%.2f z %.2f..%.2f%s' % (k, o.name, mat, n, lo[0], hi[0], lo[1], hi[1], lo[2], hi[2], '  '+'+'.join(q.type for q in o.modifiers if q.type != 'BEVEL')))
open(a[3], 'w', encoding='utf8').write('\n'.join(L))
for (n, m), s in sorted(S.items(), key=lambda x: -x[1][1]): print('CTRL %-20s %-18s x%-3d %7d  x %.1f..%.1f  n%d-%d' % (n, m, s[0], s[1], s[2], s[3], s[4], s[5]))
print('CTRL TOTAL', sum(s[1] for s in S.values()), len(L), 'caches', [o.name for o in bpy.context.scene.objects if o.hide_render], 'autres', [(o.type, o.name) for o in bpy.context.scene.objects if o.type not in ('MESH','CURVE','FONT')][:12])