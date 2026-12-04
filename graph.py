from __future__ import annotations
from random import choice
import maze


# coded by Clovis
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


# Coded by Kilian
class Tree(Node):
    def __init__(self, sons: list[Node]):
        super().__init__()
        self.sons = sons

    def add_son(self, son):
        self.sons += son


def building(node_list: maze.Maze):
    start = choice(node_list.sides)
    return treeing(start)


def treeing(start, seen=[]):
    new_tree = Tree(start, sons=[])
    sons = start.neighbors
    for son in sons:

        if son not in seen:
            seen.append(son)
            new_tree.add_son(treeing(son, seen))

    return new_tree

