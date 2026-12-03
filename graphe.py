class Node:
    def __init__(self, edges: set[Node]=None, coordinates: tuple[int, int]=None):
        self.edges = edges or set()
        self.coordinates = coordinates or (0, 0)

    def __repr__(self):
        return str(self)
        return f"Node({f'coordinates={self.coordinates}, ' if self.coordinates else ''}{f'edges={str(self.edges)}' if self.edges else ''})"

    def __str__(self):
        return f"Node({self.coordinates}"

    def add_edge(self, node: Node):
        self.edges.add(node)

    @property
    def neighbors(self):
        return self.edges

    @property
    def degree(self):
        return len(self.edges)

