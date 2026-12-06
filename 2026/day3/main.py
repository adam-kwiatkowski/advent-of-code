import logging
import sys
logger = logging.getLogger(__name__)
logger.setLevel(logging.DEBUG)
handler = logging.StreamHandler(sys.stdout)
handler.setLevel(logging.DEBUG)
formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
handler.setFormatter(formatter)
logger.addHandler(handler)


# tree_map = [list(line) for line in """
# #.#.#
# .....
# #.#.#
# .....
# #.#.#
# """.strip().split('\n')]

# tree_map = [list(line) for line in """
# #.###
# .##.#
# ##.##
# .#.#.
# .##.#
# """.strip().split('\n')]


tree_map = []
with open('day3/input.txt') as f:
    for line in f:
        tree_map.append(list(line.strip()))

def get_squares(tree_map):
    squares = []
    for row, trees in enumerate(tree_map):
        tree_idxs = []
        for i, cell in enumerate(trees):
            if cell == '#':
                tree_idxs.append(i)

        for i in range(len(tree_idxs)-1):
            for j in range(i+1, len(tree_idxs)):
                x1 = tree_idxs[i]
                x2 = tree_idxs[j]
                width = x2-x1
                y1 = row
                y2 = y1 + width
                if y2 >= len(tree_map):
                    continue

                logger.debug(f'Considering square at [{x1}][{y1}] x [{x2}][{y2}]')
                
                if tree_map[y2][x2] == '#' and tree_map[y2][x1] == '#':
                    squares.append(((x1,y1), (x2,y2)))
                    logger.debug('Yes')

    return squares

def get_rotated_squares(tree_map):
    pass


squares = get_squares(tree_map)
print(f'Found {len(squares)} squares')
