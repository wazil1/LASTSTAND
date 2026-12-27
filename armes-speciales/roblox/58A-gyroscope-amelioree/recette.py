# Recette Roblox du 58A Gyroscope ameliore, "les fissures" : memes formes et memes UV que la version normale, seules les images changent.
import os
exec(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), '58A-gyroscope', 'recette.py'), encoding='utf8').read())
def avant_cuisson(H):
    """Les images validees du cote gauche montrent le motif de la droite (scene retournee) : les fissures lisent donc -|y|."""
    vus = set()
    def refaire(t):
        if t in vus: return
        vus.add(t)
        for n in list(t.nodes):
            if n.type == 'GROUP' and n.node_tree: refaire(n.node_tree)
            if n.type != 'NEW_GEOMETRY' or not n.outputs['Position'].links: continue
            L = [l.to_socket for l in n.outputs['Position'].links]; a = t.nodes.new('ShaderNodeSeparateXYZ'); b = t.nodes.new('ShaderNodeMath'); b.operation = 'ABSOLUTE'; c = t.nodes.new('ShaderNodeMath'); c.operation = 'MULTIPLY'; c.inputs[1].default_value = -1; e = t.nodes.new('ShaderNodeCombineXYZ')
            t.links.new(n.outputs['Position'], a.inputs[0]); t.links.new(a.outputs[1], b.inputs[0]); t.links.new(b.outputs[0], c.inputs[0]); t.links.new(a.outputs[0], e.inputs[0]); t.links.new(c.outputs[0], e.inputs[1]); t.links.new(a.outputs[2], e.inputs[2])
            for s in L: t.links.new(e.outputs[0], s)
    for h in H:
        for s in h.material_slots:
            if s.material and s.material.use_nodes: refaire(s.material.node_tree)
    print('CTRL symetrie', len(vus), 'matieres')
FONCTION = 'amelioree'; REFERENCE = 'armes/58A-gyroscope/rendus/final/ahero.png'
REFERENCES = {'gauche': dict(REFERENCES['gauche'], image=_G+'agauche.png'), 'joueur': dict(REFERENCES['joueur'], image=_G+'ajoueur.png')}