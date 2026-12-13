import tqdm

def part_1(input_name, acc = 2026, if_print=False):
    input_ = open(f"day_11/{input_name}.txt", "r").read().split("\n")
    for elem in input_:
        if if_print: print(elem, end=":")
        if "if" in elem:
            calculus, condition = (elem.split("if "))
            tmp_condition = (condition.split(" "))
            tmp_calculus = (calculus.split()[2:])

            if tmp_condition[1] == "<":
                if acc < int(tmp_condition[2]):
                    if "+" in tmp_calculus:
                        acc += int(tmp_calculus[-1])
                        if if_print: print(acc)
                    elif "-" in tmp_calculus:
                        acc = int(tmp_calculus[0]) - acc
                        if if_print: print(acc)

            elif tmp_condition[1] == ">":
                    if acc > int(tmp_condition[2]):
                        if "+" in tmp_calculus:
                            acc += int(tmp_calculus[-1])
                            if if_print: print(acc)
                        elif "-" in tmp_calculus:
                            acc = int(tmp_calculus[0]) - acc
                            if if_print: print(acc)
        else:
            tmp_calculus = (elem.split(" ")[2:])
            if "+" in tmp_calculus:
                acc += int(tmp_calculus[-1])
                if if_print: print(acc)
            elif "-" in tmp_calculus:
                acc = int(tmp_calculus[0]) - acc
                if if_print: print(acc)

    return(acc)

input_="puzzle_input"
# res_to_reach = (part_1(input_, acc=2026))
# print(res_to_reach)
# ------------------------- Part 2 -------------------------

results = []
print("[")
for i in tqdm.tqdm(range(-30000000000, 30000000000)):
    res = (part_1(input_name=input_ , acc=i))
    if res == 2026:
        results.append(i)
        print(i, end=",\n")
print("]")

# output = open(f"day_11/output.txt", "r").read().split("\n")
# print(len(output))

# print((part_1(input_name=input_ , acc=15492093))) --> 2026

# res to search for: 15492093
# res for 20100 == res for 20000 --> 15510067
# for i in range(-199000, 300000) --> 1 res: 15492093

# range(-199000, 300000): 15 920 790 answer too low
# range(-300000, 300000): 30 479 556 answer too low
