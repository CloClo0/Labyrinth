class Node:
    def __init__(self, aretes: set[Node]=None, coordinates: tuple[int, int]=None):
        self.edges = aretes or set()
        self.coordinates = coordinates or (0, 0)

    def __repr__(self):
        return f"Noeud({f'aretes={self.edges}' if self.edges else ''}{f', coordinates={self.coordinates}' if self.coordinates else ''})"

    def __str__(self):
        return repr(self)

    def add_edge(self, node: Node):
        self.edges.add(node)

    @property
    def voisins(self):
        return self.edges

    @property
    def degre(self):
        return len(self.edges)

