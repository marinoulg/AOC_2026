input_="puzzle_input"
input_ = open(f"day_5/{input_}.txt", "r").read().split()
# print(input_)

def num_pressed(num, displayed_value):
    """
    [A]: When pressed, appends A to the displayed value.
    (If the displayed value was 0, it is replaced with A instead.)

    So, if the screen currently shows 0,
    pushing [3] once would change the value to 3,
    and pushing it a second time would change the value to 33.
    """
    return int(str(displayed_value)+str(num))

def multiply_num(num, displayed_value):
    """
    [*A]: When pressed, multiplies the displayed value by A.

    If the screen currently shows 0,
    pushing [*11] once would leave the value as 0;
    if the screen currently shows 123, pushing [*11] would change the value to 1353.
    """
    return displayed_value*int(str(num).replace("*", ""))

def divides_num(num, displayed_value):
    """
    [/A]: When pressed, divides the displayed value by A, rounded down.

    If the screen currently shows 118, pushing [/7] would change the value to 16;
    pushing [/7] again would change the value to 2.
    """
    return int(displayed_value/int(str(num).replace("/", "")))

def replace_A_by_B(num, displayed_value):
    """
    [A->B]: When pressed, replaces all instances of A in the displayed value with B.

    If the screen currently shows 101, pushing [1->8] would change the value to 808.
    If the screen currently shows 0, pushing [0->8] would change the value to 8.
    """
    replacing_value, replaced_value = str(num).split("->")
    return int(str(displayed_value).replace(replacing_value, replaced_value))

def oct(displayed_value):
    """
    [oct]: When pressed, replaces the displayed value with the digits of its
    octal representation.

    If the screen currently shows 123, pushing [oct] would change the value to 173;
    pushing [oct] a second time would change the value to 255.
    """
    reste = displayed_value%8
    quotient = displayed_value//8

    remainders = [reste]
    # print(quotient, reste )
    while quotient//8 != 0:
        remainders.append(quotient%8)
        quotient = quotient//8

    str_ = (str(quotient%8)+str([elem for elem in remainders[::-1]]).replace("[", "").replace("]", "").replace(",", ""))
    return (int(str_.replace(" ", "")))

def bksp(displayed_value):
    """
    [bksp]: When pressed, removes the rightmost digit of the displayed value.

    (If the displayed value only had one digit, the value becomes 0 instead.)
    If the screen currently shows 26, pushing [bksp] would change the value to 2;
    pushing [bksp] a second time would change the value to 0,
    and pushing [bksp] again would leave the value as 0.
    """
    return int(str(displayed_value)[:-1]) if int(str(displayed_value)[:-1]) != 0 else 0

def working_program(input_):
    res = []

    displayed = 0
    for elem in input_:
        elem = elem.replace("[", "").replace("]", "")
        # print(elem, end=" — ")
        try:
            if isinstance(int(elem), int):
                displayed = num_pressed(elem, displayed)
                res.append(displayed)
        except ValueError:
            next

        if elem == "oct":
            displayed = oct(displayed)
            res.append(displayed)

        elif elem == "bksp":
            displayed = bksp(displayed)
            res.append(displayed)

        elif elem.startswith("/"):
            num = int(elem.split("/")[1])
            displayed = divides_num(num, displayed)
            res.append(displayed)

        elif elem.startswith("*"):
            num = int(elem.split("*")[1])
            displayed = multiply_num(num, displayed)
            res.append(displayed)

        elif "->" in elem:
            displayed = replace_A_by_B(elem, displayed)
            res.append(displayed)
    return res

def get_new_input_examples(instr1):
    return instr1.replace("[","").split("]")[:-1]


instr1 = "[9][oct][bksp]"
instr2 = "[9][/2][/2]"
instr3 = "[9][/2]"
print(working_program(get_new_input_examples(instr1)))
print(working_program(get_new_input_examples(instr2)))
print(working_program(get_new_input_examples(instr3)))

print()
instr5 = "[9][oct][/2]"
print(working_program(get_new_input_examples(instr5)))

print()
instr8 = "[9][*9][bksp]"
instr9 = "[9]"
print(working_program(get_new_input_examples(instr8)))
print(working_program(get_new_input_examples(instr9)))

print()
instr11 = "[9][oct]"
instr13 = "[9][oct][oct]"
print(working_program(get_new_input_examples(instr11)))
print(working_program(get_new_input_examples(instr13)))
