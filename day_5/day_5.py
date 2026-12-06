from string import ascii_lowercase

class Functions():
    def num_pressed(self, num, displayed_value):
        """
        [A]: When pressed, appends A to the displayed value.
        (If the displayed value was 0, it is replaced with A instead.)

        So, if the screen currently shows 0,
        pushing [3] once would change the value to 3,
        and pushing it a second time would change the value to 33.
        """
        return int(str(displayed_value)+str(num))

    def multiply_num(self, num, displayed_value):
        """
        [*A]: When pressed, multiplies the displayed value by A.

        If the screen currently shows 0,
        pushing [*11] once would leave the value as 0;
        if the screen currently shows 123, pushing [*11] would change the value to 1353.
        """
        return displayed_value*int(str(num).replace("*", ""))

    def divides_num(self, num, displayed_value):
        """
        [/A]: When pressed, divides the displayed value by A, rounded down.

        If the screen currently shows 118, pushing [/7] would change the value to 16;
        pushing [/7] again would change the value to 2.
        """
        return int(displayed_value/int(str(num).replace("/", "")))

    def replace_A_by_B(self, num, displayed_value):
        """
        [A->B]: When pressed, replaces all instances of A in the displayed value with B.

        If the screen currently shows 101, pushing [1->8] would change the value to 808.
        If the screen currently shows 0, pushing [0->8] would change the value to 8.
        """
        replacing_value, replaced_value = str(num).split("->")
        return int(str(displayed_value).replace(replacing_value, replaced_value))

    def oct(self, displayed_value):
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

    def bksp(self, displayed_value):
        """
        [bksp]: When pressed, removes the rightmost digit of the displayed value.

        (If the displayed value only had one digit, the value becomes 0 instead.)
        If the screen currently shows 26, pushing [bksp] would change the value to 2;
        pushing [bksp] a second time would change the value to 0,
        and pushing [bksp] again would leave the value as 0.
        """
        if int(displayed_value) != 0 and displayed_value > 10 : return int(str(displayed_value)[:-1])
        else: return 0

    def working_program(self, input_, print_=False):
        res = []
        displayed = 0
        for elem in input_:
            elem = elem.replace("[", "").replace("]", "")
            try:
                if isinstance(int(elem), int):
                    displayed = Functions().num_pressed(elem, displayed)
                    res.append(displayed)
                    if print_: print((elem, displayed))
            except ValueError:
                next

            if elem == "oct":
                displayed = Functions().oct(displayed)
                res.append(displayed)
                if print_: print((elem, displayed))

            elif elem == "bksp":
                displayed = Functions().bksp(displayed)
                res.append(displayed)
                if print_: print((elem, displayed))

            elif elem.startswith("/"):
                num = int(elem.split("/")[1])
                displayed = Functions().divides_num(num, displayed)
                res.append(displayed)
                if print_: print((elem, displayed))

            elif elem.startswith("*"):
                num = int(elem.split("*")[1])
                displayed = Functions().multiply_num(num, displayed)
                res.append(displayed)
                if print_: print((elem, displayed))

            elif "->" in elem:
                displayed = Functions().replace_A_by_B(elem, displayed)
                res.append(displayed)
                if print_: print((elem, displayed))
        return res

def create_dict_letters(input_):
    mydict = {}
    for i, elem in enumerate(input_):
        mydict[ascii_lowercase[i]] = (elem)
    return mydict

def possible_combs(with_b, res, letter, mydict, print_=False):
    for elem in with_b:
        # with c
        elem = elem.replace(letter,"y")
        elem = elem.replace("b",letter)
        elem = elem.replace("y","b")
        un, dos, tres = elem
        if print_: print(elem, Functions().working_program([mydict[un], mydict[dos], mydict[tres]]))
        res.append(Functions().working_program([mydict[un], mydict[dos], mydict[tres]]))
    return res

def tmp_for_1_step(input_, poss_combinations_, important_letter, print_=False):
        mydict = create_dict_letters(input_)
        important_letters = []
        for letter in mydict:
            try:
                if isinstance(int(mydict[letter].replace("[", "").replace("]", "")), int): important_letters.append(letter)
            except ValueError: next

        poped = input_.pop(0)
        input_.append(poped)
        mydict = create_dict_letters(input_)
        if print_: print(input_, end=" — ")

        res = []
        for letter_to_test_out in (ascii_lowercase[:len(mydict)]):
            res = possible_combs(poss_combinations_, res, letter_to_test_out, mydict, print_=print_)

        res.append(Functions().working_program([mydict[important_letter], mydict[important_letter], mydict[important_letter]]))
        if print_: print(important_letter, Functions().working_program([mydict[important_letter], mydict[important_letter], mydict[important_letter]]))

        results = []
        for elem in res:
            un, deux, trois = elem
            results.append(un)
            results.append(deux)
            results.append(trois)

        # print(len(results))
        if print_: print(len(set(results)))
        if print_: print(list(set(results)), end=" — ")
        if print_: print(sum(list(set(results))))

        return res, input_, list(set(results))

def get_poss_combinations(input_name, part1=True, part2=False):
    if input_name == "example":
        if part1: poss_combinations = ["aba","abb","abc",
                                       "abd","abe","abf",

                                       "aaa", "aab", "aac",
                                       "aad","aae", "aaf",

                                       "aab", "abb", "acb",
                                       "adb","aeb","afb"]
        else:
            poss_combinations = ["aba","abb","abc",
                                 "abd","abe","abf",
                                 "aaa", "aab", "aac",
                                 "aad","aae", "aaf",
                                 "aab", "abb", "acb",
                                 "adb","aeb","afb",

                                 "abaa", "abab", "abac",
                                 "abad", "abae", "abaf",
                                 "abaa", "abba", "abca",
                                 "abda", "abea", "abfa",
                                 "aaba", "aabb", "aabc",
                                 "aabd", "aabe", "aabf"
                                 "aaba", "aabb", "aabc",
                                 "aabd", "aabe", "aabf"

                                 ]




    elif input_name == "puzzle_input":
        if part1: poss_combinations = ["aba","abb","abc",
                             "abd","abe","abf",
                             "abg","abh", "abi",

                             "aaa", "aab", "aac",
                             "aad","aae", "aaf",
                             "aag","aah", "aai",

                             "aab", "abb", "acb",
                             "adb","aeb","afb",
                             "agb","ahb","aib"]



    return poss_combinations

def result_part1(input_name, print_=False, part1=True, part2=False):
    poss_combinations = get_poss_combinations(input_name, part1, part2)
    input_ = open(f"day_5/{input_name}.txt", "r").read().split()
    important_letter = "a"

    res, input_, results = tmp_for_1_step(input_, poss_combinations, important_letter, print_)

    resultats = []
    for _ in range(len(input_)):
        res, input_, results = tmp_for_1_step(input_, poss_combinations, important_letter, print_)
        resultats.append(results)
        if print_: print()

    all_res_ever_part1 = []
    for mini_res in resultats:
        for elem in set(mini_res):
            all_res_ever_part1.append(elem)
    res = (list(set((all_res_ever_part1))))
    if print_: print(sorted(res))
    if print_: print(len(res))
    print(sum(res))
    return res

result_part1(input_name="puzzle_input", print_=False)
result_part1(input_name="example", print_=False, part1=True)

# ----- Part 2 -----
input_ = open(f"day_5/example.txt", "r").read().split()
print(Functions().working_program(input_, print_=True))
