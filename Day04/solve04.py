#------------------------------------------------------------------
# Advent of code 2026
# - Day 03
#
# author: eudaemon
# -----------------------------------------------------------------
test = '''rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???'''

from itertools import combinations

def read_input(filename):
    with open(filename, 'r') as f:
        data = f.read().strip()
    return data

# Solving Part 1
# -----------------------------------------------------------------   

def _valid_instr(barcode: str, instr: str) -> bool:
    N = len(barcode)
    n = len(instr)
    times = int(N / n) + 1
    instr_str = instr * times

    for i in range(len(instr_str) - N + 1):
        valid = True
        for j in range(N):
            if instr_str[i + j] == '?' or barcode[j] == '?':
                continue
            if instr_str[i + j] != barcode[j]:
                valid = False
                break
        if valid:
            return True
        
    return False

def required_instructions(barcode: str) -> int:
    used_colors = set(barcode)
    if (len(used_colors) == 1) or (len(used_colors) == 2 and '?' in used_colors):
        return 1
    for i in range(1, len(barcode)):
        for comb in combinations(barcode, i):
            valid_comb = True
            for color in used_colors:
                if color == '?':
                    continue
                if color not in comb:
                    valid_comb = False
                    break

            if not valid_comb:
                continue
            if _valid_instr(barcode, ''.join(comb)):
                return len(comb)
    return 0

def part1(data: str):
    result = 0
    for i, barcode in enumerate(data.splitlines()):
        num_inst = required_instructions(barcode)
        result += num_inst
    return result

# Solving Part 2
# -----------------------------------------------------------------

def part2(data: str):
    return False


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
    