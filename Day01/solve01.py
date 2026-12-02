#------------------------------------------------------------------
# Advent of code 2026
# - Day 01
#
# author: eudaemon
# -----------------------------------------------------------------

from collections import Counter

TEST = False
test = '''57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76'''.splitlines()

def read_input(filename):
    with open(filename, 'r') as f:
        return f.read().splitlines()

def parse_input(data):
    return data

# Solving Part 1
# -----------------------------------------------------------------
def part1(data):
    count_ids = Counter(data) 
    res = 1
    for part_id, _ in count_ids.most_common(3):
        res *= int(part_id)
    return res


# Solving Part 2
# -----------------------------------------------------------------
def part2(data):
    count_ids = Counter(data) 
    res = 1
    for part_id, _ in count_ids.most_common()[-3:]:
        res *= int(part_id)
    return res


# Main
# -----------------------------------------------------------------
if __name__ == "__main__":
    if TEST:
        parsed_data = test
    else:
        input_data = read_input('Day01/input.txt')
        parsed_data = parse_input(input_data)
    
    result1 = part1(parsed_data)
    print(f"Part 1: {result1}")
    
    result2 = part2(parsed_data)
    print(f"Part 2: {result2}")
    