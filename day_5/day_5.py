from string import ascii_lowercase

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
    if int(displayed_value) != 0 and displayed_value > 10 : return int(str(displayed_value)[:-1])
    else: return 0

def working_program(input_):
    res = []
    displayed = 0
    for elem in input_:
        elem = elem.replace("[", "").replace("]", "")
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

def create_dict_letters(input_):
    mydict = {}
    for i, elem in enumerate(input_):
        mydict[ascii_lowercase[i]] = (elem)
    return mydict

def combination_with_X(with_b, res, important_letter, mydict, first_to_replace="b"):
    for elem in with_b:
        elem = elem.replace(important_letter,"y")
        elem = elem.replace(first_to_replace,important_letter)
        elem = elem.replace("y",first_to_replace)
        un, dos, tres = elem
        # print(elem, working_program([mydict[un], mydict[dos], mydict[tres]]))
        res.append(working_program([mydict[un], mydict[dos], mydict[tres]]))
    return res

def result(input_, poss_combinations, important_letter):
    mydict = create_dict_letters(input_)
    tmp = []
    for letter in mydict.keys():
        tmp = combination_with_X(poss_combinations, tmp, important_letter=important_letter, mydict=mydict, first_to_replace=letter)
    tmp.append(working_program([mydict[important_letter], mydict[important_letter], mydict[important_letter]]))

    results = []
    for elem in tmp:
        un, deux, trois = elem
        results.append(un)
        results.append(deux)
        results.append(trois)

    return (list(set(results)))

input_ex ="example"
input_ex = open(f"day_5/{input_ex}.txt", "r").read().split()
poss_combinations_ex = ["abb", "abc", "abd",
                        "abe", "abf", "acb",
                        "adb", "aeb", "afb",
                        "aab", "aba"]
print("example:", sum(result(input_ex, poss_combinations_ex, "a")))

def part1_puzzle_input():
    # 8205 too low
    # 10523 "That's not the right answer."
    # 11411 "That's not the right answer."
    # 12789 "That's not the right answer."

    input_ ="puzzle_input"
    input_ = open(f"day_5/{input_}.txt", "r").read().split()

    # Possible combinations on paper for puzzle_input
    # ["abc","abd","abe",
    # "abf","abg","abh",
    # "abi","aba","abb",
    # "acb","adb","aeb",
    # "afb","agb","ahb",
    # "aib", "abb"]

    poss_combinations_with_b = ["bac","bad","bae",
                                "baf","bag","bah",
                                "bai","bab","baa",
                                "bca","bda","bea",
                                "bfa","bga","bha",
                                "bia","baa"]

    poss_combinations_with_i = ["ibc","ibd","ibe",
                                "ibf","ibg","ibh",
                                "iba","ibi","ibb",
                                "icb","idb","ieb",
                                "ifb","igb","ihb",
                                "iab"]

    combinations_with_b_i =["ibb", "iib", "ibi",
                            "bbi", "bib", "bii"]

    puzzle = result(input_, poss_combinations_with_b, "b")
    puzzle2 = result(input_, poss_combinations_with_i, "i")
    puzzle3 = result(input_, combinations_with_b_i, "b")
    puzzle4 = result(input_, combinations_with_b_i, "i")

    for elem in puzzle2:
        puzzle.append(elem)
    for elem in puzzle3:
        puzzle.append(elem)
    for elem in puzzle4:
        puzzle.append(elem)

    # print(len(puzzle))
    # print(len(set(puzzle)))
    print(sum(list(set(puzzle))))

# part1_puzzle_input()
