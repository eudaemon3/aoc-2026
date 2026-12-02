#------------------------------------------------------------------
# Advent of code 2026
# - Day 02
#
# author: eudaemon
# -----------------------------------------------------------------

from collections import Counter

TEST = False
test = "vrvbvg"
COLOR_LIST = "roygbv"
COLOR_DICT = dict([(val, i) for i, val in enumerate(COLOR_LIST)])

def read_input(filename):
    with open(filename, 'r') as f:
        return f.read()


# Solving Part 1
# -----------------------------------------------------------------
def calc_col_diff(start: str, end: str) -> int:
    id_0 = COLOR_DICT[start]
    id_f = COLOR_DICT[end]
    l = len(COLOR_DICT)

    result = 0
    if id_0 == id_f:
        result = l
    elif id_f > id_0:
        result = id_f - id_0
    else:
        result = l - id_0 + id_f
    return result
        

def part1(data):
    result = 0
    color_init = "r"
    for color in data:
        result += calc_col_diff(color_init, color)
        color_init = color

    return result

# Solving Part 2
# -----------------------------------------------------------------
def part2(data):
    color_init = "r"
    col_counter = Counter(data)
    l = len(COLOR_LIST)
    result = l * col_counter[color_init]

    for color in COLOR_LIST[-1:0:-1]:
        if not col_counter[color]:
            continue

        result += calc_col_diff(color_init, color) 
        result += l * (col_counter[color] - 1)
        color_init = color

    return result


# Main
# -----------------------------------------------------------------
if __name__ == "__main__":
    if TEST:
        input_data = test
    else:
        input_data = read_input('input.txt')
  
    result1 = part1(input_data)
    print(f"Part 1: {result1}")
    
    result2 = part2(input_data)
    print(f"Part 2: {result2}")