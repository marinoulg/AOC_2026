input_="example"
program = open(f"day_2/{input_}.txt", "r").read().split()[0]

repeating_pattern = "roygbv"
print(program)
print(repeating_pattern[0:])
print()

i = 0
j = 0
iter_ = 0

def one_round(repeating_pattern, i, j):
    if i < len(repeating_pattern): start = repeating_pattern[i]
    else: start = repeating_pattern[0]
    print("start:", start)
    next_program = program[j]
    print('next_program:', next_program)
    right = repeating_pattern[i:]
    left = repeating_pattern[:i]
    print(right+left)
    for i, elem in enumerate(right+left):
        # print(elem)
        if elem == next_program:
            print("i:", i)
            if i > 0: return i, right+left
            else: return len(repeating_pattern), right+left

print(f"Iteration {iter_}")
i, repeating_pattern = one_round(repeating_pattern, i, j)
print(i)
iter_+=1
print()

print(f"Iteration {iter_}")
j+= 1
i, repeating_pattern = one_round(repeating_pattern, i, j)
print(i)
iter_+=1
print()

print(f"Iteration {iter_}")
j+= 1
i, repeating_pattern = one_round(repeating_pattern, i, j)
print(i)
iter_+=1
print()
print(repeating_pattern)

print(f"Iteration {iter_}")
j+= 1
i, repeating_pattern = one_round(repeating_pattern, i, j)
print(i)
iter_+=1
print()

print(f"Iteration {iter_}")
j+= 1
i, repeating_pattern = one_round(repeating_pattern, i, j)
print(i)
iter_+=1
print()
