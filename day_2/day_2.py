input_="puzzle_input"
program = open(f"day_2/{input_}.txt", "r").read().split()[0]

repeating_pattern = "roygbv"
# print(program)
# print(repeating_pattern[0:])
# print()

def one_round(repeating_pattern, i, next_letter):
    # next_program = program[j]
    right = repeating_pattern[i:]
    left = repeating_pattern[:i]
    # print(right+left)
    for i, elem in enumerate(right+left):
        if elem == next_letter:
            if i > 0: return i, right+left
            else: return len(repeating_pattern), right+left

def get_list_of_moves(program, repeating_pattern):
    i = 0
    res = []
    for letter in program:
        i, repeating_pattern = one_round(repeating_pattern, i, letter)
        res.append(i)

    return res

def part1(program):
    res = get_list_of_moves(program, repeating_pattern)
    result = 0
    for elem in res:
        result += elem

    return (result)

print(part1(program))

#  -----
# part2
# program = "rybryb"

def one_round_custom_tmp(repeating_pattern, i, next_letter):
    for i, elem in enumerate(repeating_pattern):
        if elem == next_letter:
            if i > 0: return i
            else: return len(repeating_pattern)

def get_dict_1_round(program, repeating_pattern):
    i = 0
    program_bis = "".join(sorted(list(set(program))))
    mydict = {}
    for letter in program_bis:
        i = one_round_custom_tmp(repeating_pattern, i, letter)
        mydict[i] = letter
    return mydict

def one_round_part2(program, repeating_pattern, res):
    mydict = get_dict_1_round(program, repeating_pattern)
    letter = (mydict[max(mydict)])
    res.append(letter)
    program = program.replace(letter, "", 1)
    return program, res

def part2(program, repeating_pattern):
    res = []
    for _ in range(len(program)):
        program, res = one_round_part2(program, repeating_pattern, res)
    return (part1("".join(res)))

print(part2(program, repeating_pattern))
