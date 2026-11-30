from generation import Maze

# Création d'un labyrinthe vide de taille 15x10
maze = Maze(15, 10)
print('maze:')
for row in maze:
    print(row)

node_coordinates = (1,0)
print(f'adjacence au point {node_coordinates}{' '*6}: {maze.adjacent(node_coordinates)}')
maze[0, 0].add_edge(maze[0,1]) # création artificielle d'une arete entre la case/noeud (0,0) et (0,1)
print(f'adjacence isolée au point{node_coordinates}: {maze.adjacent_isole(node_coordinates)}')
