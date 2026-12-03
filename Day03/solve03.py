#------------------------------------------------------------------
# Advent of code 2026
# - Day 03
#
# author: eudaemon
# -----------------------------------------------------------------
test = '''#######
#######
#######
#######
#######
#######
#######'''

def read_input(filename):
    with open(filename, 'r') as f:
        data = f.read().strip()
    return data

# Solving Part 1
# -----------------------------------------------------------------

def find_tree_squares(
    tree_grid: list[list[int]], 
    pos_y: int, 
    pos_x: int, 
    height: int, 
    width: int
) -> int:
    count_sqares = 0
    d = 1
    while (pos_x + d < width) and (pos_y + d < height):
        up_r = tree_grid[pos_y][pos_x + d] == "#"
        down_l = tree_grid[pos_y + d][pos_x] == "#"
        down_r = tree_grid[pos_y + d][pos_x + d] == "#"
        count_sqares += (up_r and down_l and down_r)
        d += 1

    return count_sqares

            

def part1(data: str):
    tree_grid = data.splitlines()
    height, width = len(tree_grid), len(tree_grid[0])

    result = 0
    for iy, line in enumerate(tree_grid):
        for ix, tree in enumerate(line):
            if tree == "#":
                sqares = find_tree_squares(
                    tree_grid, iy, ix, height, width
                )
                # print(f"({iy}, {ix} : {sqares})")
                result += sqares

    return result

# Solving Part 2
# -----------------------------------------------------------------

from math import dist

def find_tree_rot_sq(
    tree_grid: list[list[int]], 
    seen_squares: set[tuple[int,int]],
    pos_y: int, 
    pos_x: int, 
    height: int, 
    width: int
) -> int:

    for iy in range(pos_y, height):
        for ix in range(width):

            if (iy == pos_y and ix <= pos_x) or tree_grid[iy][ix] != "#":
                continue

            y_diff = abs(pos_y - iy)
            x_diff = abs(pos_x - ix)

            n_x1 = pos_x + y_diff
            n_y1 = pos_y + x_diff
            n_x2 = ix + y_diff
            n_y2 = iy + x_diff

            in_grid = (
                0 <= n_x1 < width and
                0 <= n_y1 < height and
                0 <= n_x2 < width and
                0 <= n_y2 < height
            )

            if not in_grid:
                continue

            diag1 = dist((pos_y, pos_x), (n_y2, n_x2))
            diag2 = dist((iy, ix), (n_y1, n_x1))

            valid_sqare = (
                tree_grid[n_y1][n_x1] == "#" and
                tree_grid[n_y2][n_x2] == "#" and
                diag1 == diag2 
            )
            
            if not valid_sqare:
                continue

            square = sorted(
                [(pos_y, pos_x), (iy, ix), (n_y1, n_x1), (n_y2, n_x2)],
                key=lambda k: (k[0], k[1])
            )

            if len(set(square)) == 4:
                seen_squares.add(tuple(square))
    


def part2(data: str):
    tree_grid = data.splitlines()
    height, width = len(tree_grid), len(tree_grid[0])

    seen_squares = set()
    for iy, line in enumerate(tree_grid):
        for ix, tree in enumerate(line):
            if tree == "#":
                find_tree_rot_sq(
                    tree_grid, seen_squares, iy, ix, height, width
                )
    # print(seen_squares)
    return len(seen_squares)

# Main
# -----------------------------------------------------------------
TEST = False
if __name__ == "__main__":
    if TEST:
        input_data = test
    else:
        input_data = read_input('input.txt')
    
    result1 = part1(input_data)
    print(f"Part 1: {result1}")
    
    result2 = part2(input_data)
    print(f"Part 2: {result2}")
    