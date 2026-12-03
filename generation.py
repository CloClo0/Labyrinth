# Codé par Clovis
from graphe import Node


class Maze:
    """
    Création d'un objet contenant les dimensions du labyrinthe, ainsi que les cases sous forme de noeud
    Possibilité d'utiliser `Maze[x, y]` pour récupérer directement la case (noeud) à cette position
    """
    def __init__(self, width: int=None, height: int=None, maze: list[list[Node]]=None):
        self.WIDTH = width or 10
        self.HEIGHT = height or 10
        self.maze = maze or [[Node(coordinates=(j, i)) for j in range(self.WIDTH)] for i in range(self.HEIGHT)]

    def __iter__(self):
        for row in self.maze:
            yield row

    def __getitem__(self, item):
        # Permet d'utiliser self[x, y] pour récupérer le noeud à ces coordonnées
        if not isinstance(item, tuple):
            raise ValueError('`item` must be tuple of coordinates x and y')

        x, y = item
        return self.maze[y][x]

    def __repr__(self):
        return f'Maze(width={self.WIDTH}, height={self.HEIGHT}{f', maze={self.maze})' if self.maze else ''})'

    def __str__(self):
        return repr(self)

    def adjacent(self, coordinates: tuple[int, ...]):
        """
        Trouve les cases adjacentes à la case donnée
        """
        x, y, *_ = coordinates
        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
        adjacents = tuple(self[x + dx, y + dy] for dx, dy in directions if 0<=x+dx<self.WIDTH and 0<=y+dy<self.HEIGHT)

        return adjacents
    @property
    def sides(self):
        edges=[]
        for line in self.maze:
            for node in line:
                x, y = node.coordinates
                if x == 0 or x == self.width - 1 or y == 0 or y == self.lenght - 1:
                    edges.append(node)
        return edges
    def adjacent_isole(self, coordinates: tuple[int, ...]):
        """
        Trouve les cases adjacentes sans chemin déjà existant (noeud sans aretes)
        """
        return tuple(adjacent for adjacent in self.adjacent(coordinates) if not adjacent.degre)
