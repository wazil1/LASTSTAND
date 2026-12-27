# Les images validees du cote gauche sont souvent des rendus de la scene retournee : elles montrent a gauche le motif de droite.
# symetriser(objets) : les matieres de ces objets lisent (x, -|y|, z), donc les deux cotes portent le motif de droite. A appeler dans avant_cuisson.
def symetriser(objets):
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
    for h in objets:
        for s in h.material_slots:
            if s.material and s.material.use_nodes: refaire(s.material.node_tree)
    print('CTRL symetrie', len(vus), 'matieres')