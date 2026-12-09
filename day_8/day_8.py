from datetime import datetime
from tqdm import tqdm

input_="puzzle_input"
# input_="example"
input_ = open(f"day_8/{input_}.txt", "r").read().split("\n")

def initialize(input_, print_=False):
    password_chars = {}
    for elem in input_:
        if "Seed" in elem:
            seed = (elem.split(": "))[1]
            password_chars["seed"] = seed
        elif "start" in elem:
            start = (elem.split(": "))[1]
            start = int(start)
            password_chars["start"] = start
        elif "length" in elem:
            length = (elem.split(": "))[1]
            length = int(length)
            password_chars["length"] = length


    if print_: print(password_chars)
    if print_: print()
    seed_copy = password_chars["seed"]
    length = password_chars["length"]
    start = password_chars["start"]
    return seed_copy, length, start


def part1(input_, print_=False):
    seed_copy, length, start = initialize(input_, print_)
    i = 0
    for i in range(length+start):
        for elem in (seed_copy[i:2*i+1])[::-1]:
            seed_copy+=elem

    if print_: print(seed_copy[:start+length])
    answer = seed_copy[start-1:start-1+length] # start-1 bc first idx == 0

    return seed_copy

# print(part1(input_))

# part 2
def part2(input_, print_=False):
    seed_copy, length, start = initialize(input_)
    i = 0
    length_seed_copy = len(seed_copy)
    # I want to know the index of when it starts over
    while seed_copy.count(seed_copy[:length_seed_copy]) != 2:
        for elem in (seed_copy[i:2*i+1])[::-1]:
            seed_copy+=elem
        i+=1

    new_start = 100000000000000

    # because its modulo will be the remainder after each cycle is done
    modulo = (new_start%i)
    new_start = (seed_copy[i:].find(seed_copy[:length_seed_copy]))
    answer = (seed_copy[i+new_start:i+new_start+modulo][-length:])
    return answer

now = datetime.now()
res = (part2(input_))
after = datetime.now()
print(res, after-now)
