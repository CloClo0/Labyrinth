import argparse
from generation import Maze

if __name__ == '__main__':
    parser = argparse.ArgumentParser(prog="maze", description="CLI tool for the Maze")
    parser.add_argument('-s', '--size', default=(40, 20), type=int, nargs=2, metavar=('maze length',  'maze height'), help="size of the maze as (length, height)")
    parser.add_argument('-g', '--gui', type=str, choices=['console', 'gui'], default='console', help="size of the maze as (length, height)")
    args = parser.parse_args()

    do_print = args.gui == 'console'

    # Création d'un labyrinthe vide de taille
    maze = Maze(*args.size)
    maze.generate(do_print=do_print)
    maze.show()
