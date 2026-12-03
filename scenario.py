import graphe
from generation import Maze

# Création d'un labyrinthe vide de taille 15x10
maze = Maze(40, 20)

node_coordinates = (1,0)
#maze[0, 0].add_edge(maze[0,1]) # création artificielle d'une arete entre la case/noeud (0,0) et (0,1)
#print(f'adjacence isolée au point{node_coordinates}: {maze.adjacent_isolated(node_coordinates)}')
maze.generate()
#maze.show()
#print(*(str(graph) for graph in maze.get_sub_graphs() ), sep='\n')
