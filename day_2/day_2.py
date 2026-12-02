input_="puzzle_input"
program = open(f"day_2/{input_}.txt", "r").read().split()[0]

repeating_pattern = "roygbv"
# print(program)
# print(repeating_pattern[0:])
# print()

def one_round(repeating_pattern, i, j):
    next_program = program[j]
    right = repeating_pattern[i:]
    left = repeating_pattern[:i]
    for i, elem in enumerate(right+left):
        if elem == next_program:
            if i > 0: return i, right+left
            else: return len(repeating_pattern), right+left

def get_list_of_moves(program, repeating_pattern):
    i = 0
    res = []
    for j in range(len(program)):
        i, repeating_pattern = one_round(repeating_pattern, i, j)
        res.append(i)

    return res

def part1():
    res = get_list_of_moves(program, repeating_pattern)
    result = 0
    for elem in res:
        result += elem

    return (result)

print(part1())


