# Codé par Clovis
import random
from typing import Generator
from graph import Node


class Maze:
    """
    Création d'un objet contenant les dimensions du labyrinthe, ainsi que les cases sous forme de noeud
    Possibilité d'utiliser `Maze[x, y]` pour récupérer directement la case (noeud) à cette position
    """
    def __init__(self, length: int=None, height: int=None, maze: list[list[Node]]=None):
        self.length = length or 10
        self.height = height or 10
        self.map = maze or [[Node(coordinates=(j, i)) for j in range(self.length)] for i in range(self.height)]

    def __iter__(self) -> Generator[Node]:
        return (square for line in self.map for square in line)

    def __getitem__(self, item):
        # Permet d'utiliser self[x, y] pour récupérer le noeud à ces coordonnées
        if not isinstance(item, tuple):
            raise ValueError('`item` must be tuple of coordinates x and y')

        x, y = item
        return self.map[y][x]

    def __repr__(self):
        return f'Maze(width={self.length}, height={self.height}{f', maze={self.map})' if self.map else ''})'

    def __str__(self):
        return self.render()

    def adjacent(self, coordinates: tuple[int, ...]):
        """
        Trouve les cases adjacentes à la case donnée
        """
        x, y, *_ = coordinates
        directions = ((-1, 0), (1, 0), (0, -1), (0, 1))
        adjacents = tuple(self[x + dx, y + dy] for dx, dy in directions if 0 <= x + dx < self.length and 0 <= y + dy < self.height)

        return adjacents

    def adjacent_isolated(self, coordinates: tuple[int, ...]):
        """
        Trouve les cases adjacentes sans chemin déjà existant (noeud sans aretes)
        """
        return tuple(adjacent for adjacent in self.adjacent(coordinates) if not adjacent.degree)

    def get_sub_graphs(self):
        """
        À déplacer dans fichier graphe et dans Graph (non codé pour l'instant)
        """
        sub_graphs = list()
        unexplored_nodes = list(self)
        while unexplored_nodes:
            node = unexplored_nodes.pop()
            sub_graph = {node}
            to_explore = {node}
            while to_explore:
                current = to_explore.pop()
                for neighbor in current.neighbors:
                    if neighbor in unexplored_nodes:
                        unexplored_nodes.remove(neighbor)
                        sub_graph.add(neighbor)
                        to_explore.add(neighbor)

            sub_graphs.append(sub_graph)

        return sub_graphs

    def _get_random_square(self):
        """
        return a random unlinked square
        """
        return random.choice([square for square in self if square.degree == 0])

    def generate(self, do_print: bool=False):
        """
        Génère un labyrinthe, le point de départ et d'arrivé est défini dans la résolution du labyrinthe
        Fonctionnement de l'algorithme :
        -> si aucune case n'est dans la liste des noeuds à explorer, on en choisit une au hasard,
        -> Pour chaque on selectionne tous les voisins de degré 0
        -> pour chacun des noeuds, on ajoute ou non une liaison (1 chance sur 2),
        si une liaison est créé, on rajoute le noeud à ceux à explorer
        On arrête quand tous les noeuds été exploré
        """
        # Generate sub graphs
        unexplored_nodes = list(self)
        to_explore = set()
        while unexplored_nodes:
            # choose a random node as a start point
            to_explore.add(self._get_random_square())
            while to_explore:
                # take one of the node to explore
                square: Node = to_explore.pop()
                if square in unexplored_nodes:
                    unexplored_nodes.remove(square)
                # take its isolated neighbors (with no edge)
                neighbors = self.adjacent_isolated(square.coordinates)
                # for each neighbor, create or not an edge (randomly)
                for neighbor in neighbors:
                    if random.randint(0,1) and neighbor in unexplored_nodes:
                        to_explore.add(neighbor)
                        neighbor.add_edge(square)
                        square.add_edge(neighbor)
                        if do_print: self.show()


        # link subgraphs
        graphs = list(self.get_sub_graphs())
        sub_graph = set(graphs.pop())

        while graphs:
            sub_graph_walls = [(node, neighbor) for node in sub_graph for neighbor in self.adjacent(node.coordinates) if neighbor not in sub_graph]
            node, neighbor = random.choice(sub_graph_walls)
            node.add_edge(neighbor)
            neighbor.add_edge(node)

            reached = [graph for graph in graphs if neighbor in graph][0]
            graphs.remove(reached)
            sub_graph.update(reached)
            if do_print: self.show()

        return self

    def solve(self) -> list[Node]:
        """
        Solutionne le labyrinthe en ajoutant l'entrée et la sortie
        :return: la liste des noeuds donnant solution
        """
        pass

    def _connected(self, a, b):
        return b in a.neighbors

    def _has_wall(self, a, b):
        """Retourne True si il y a un mur entre les deux """
        def inside(c):
            return 0 <= c[0] < self.length and 0 <= c[1] < self.height

        if not inside(a) and not inside(b):
            return False              # both outside the maze: nothing to draw
        if not inside(a) or not inside(b):
            return True               # outer border
        return not self._connected(self[a], self[b])

    def render(self, square_size: int = 3) -> str:
        # key: (up, down, left, right)
        chars = {
            (0,0,0,0): ' ',
            (1,0,0,0): '│', (0,1,0,0): '│', (1,1,0,0): '│',
            (0,0,1,0): '─', (0,0,0,1): '─', (0,0,1,1): '─',
            (0,1,0,1): '┌', (0,1,1,0): '┐', (1,0,0,1): '└', (1,0,1,0): '┘',
            (1,1,0,1): '├', (1,1,1,0): '┤', (0,1,1,1): '┬', (1,0,1,1): '┴',
            (1,1,1,1): '┼',
        }
        lines = []
        for y in range(self.height + 1):
            border, row = '', ''
            for x in range(self.length + 1):
                # the 4 wall segments meeting at the corner (x, y)
                up    = self._has_wall((x-1, y-1), (x, y-1))
                down  = self._has_wall((x-1, y),   (x, y))
                left  = self._has_wall((x-1, y-1), (x-1, y))
                right = self._has_wall((x, y-1),   (x, y))

                border += chars[up, down, left, right]
                if x < self.length:
                    border += '─'*square_size if right else ' '*square_size
                if y < self.height:
                    row += '│' if down else ' '
                    if x < self.length:
                        row += ' '*square_size  # inside of the square
            lines.append(border)
            if y < self.height:
                lines.append(row)
        return '\n'.join(lines)

    def show(self):
        """
        affiche le labyrinthe dans la console
        """
        print(self.render())
