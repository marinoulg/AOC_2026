input_="puzzle_input"
input_ = open(f"day_11/{input_}.txt", "r").read().split("\n")

def part_1(input_, acc = 2026, if_print=False):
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

print(part_1(input_, if_print=True))
