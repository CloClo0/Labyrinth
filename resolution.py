# Codé par Kilian
from graphe import Node
from random import choice
from generation import Maze



class Tree(Node):
    def __init__(self, sons: list[Node]) :
        super().__init__()
        self.sons = sons
    
    def add_son(self, son):
        self.sons += son
        
def building(node_list: Maze):
    start = choice(node_list.sides)
    return treeing(start)
   
    
def treeing(start,seen=[]):
    new_tree = Tree(start, sons = [])
    sons = start.neighbors
    for son in sons:
        
        if son not in seen:
            seen.append(son)
            new_tree.add_son(treeing(son,seen))
            
    return new_tree
