# Rend la vue joueur du Chalumeau d'origine (camera JOUEUR de la recette) : aucune image validee n'existe pour cette vue.
# Repris de roblox/outils/comparer.py ; n'ecrit que dans studio/gravite-feu.   lancer.ps1 -Script ...\joueur-57B.py -Arguments roblox\57B-chalumeau,1280,32
import bpy, sys, os, json
sys.dont_write_bytecode = True; ICI = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(ICI, '..', '..', 'outils'))
from mathutils import Vector
from alleger import charger_recette, charger_arme, construire
a = sys.argv[sys.argv.index('--')+1:]; d = os.path.abspath(a[0]); L = int(a[1]); R = charger_recette(d); arme = charger_arme(R); c = json.load(open(os.path.join(d, 'camera.json'))); construire(arme, R.FONCTION, R.GRAINE)
p, v, foc = R.JOUEUR; arme.studio(Vector(c['cible']), [(Vector(c['cam']), 50, os.path.join(bpy.app.tempdir, 'jete.png'))], 1, (64, 36)); sc = bpy.context.scene; sc.cycles.samples = int(a[2]); sc.render.resolution_x, sc.render.resolution_y = L, L*9//16
k = sc.camera; k.data.lens = foc; k.data.dof.use_dof = False; k.location = p; k.rotation_euler = (Vector(v)-Vector(p)).to_track_quat('-Z','Y').to_euler(); sc.render.filepath = os.path.join(ICI, 'original-joueur-%s.png' % os.path.basename(d)); bpy.ops.render.render(write_still=True); print('CTRL ecrit', sc.render.filepath)
