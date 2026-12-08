from pprint import pprint

input_="puzzle_input"
# input_="example"
input_ = open(f"day_7/{input_}.txt", "r").read().split("\n")[:-1]

def create_dict(input_):
    mydict = {}
    for elem in input_:
        if "is at" in elem: letter, coords = elem.split(" is at "); x,y = coords.split(","); mydict[letter] = (int(x), int(y));
    return mydict

def implement_dict(input_, mydict):
    for elem in input_:
        if "is at" not in elem:
            letter_in_dict = elem.split(" is ")[-1].split(" ")[-1]
            if letter_in_dict in mydict and "between" not in elem:
                elem = elem.split(" is "); el = elem[1].split(" from ")

                coords = el[0].replace("+","").split(",")
                x,y = ((coords[0], coords[1])); x,y = int(x), int(y)
                elem.append((x,y)); elem.append(el[1])

                new_letter = elem[0]
                if new_letter not in mydict: mydict[new_letter] = (mydict[letter_in_dict][0] + x, mydict[letter_in_dict][1] + y)

            elif letter_in_dict in mydict and "between" in elem:
                elem = elem.split(" is between ")
                other_in_dict_letter = elem[1].split(" and ")[0]
                if other_in_dict_letter in mydict: new_letter = elem[0]; x_1, y_1 = mydict[letter_in_dict]; x_2, y_2 = mydict[other_in_dict_letter]; mydict[new_letter] = (((x_1+x_2)/2),((y_1+y_2)/2))
    return mydict

def part1(input_, print_=False):
    mydict = create_dict(input_)
    c = 0
    while "SHOVEL" not in mydict:
        length = len(mydict); mydict = implement_dict(input_, mydict)
        if len(mydict) == length: c+=1
        if c == 20: break

    if print_: pprint(mydict)
    if print_: print()

    if "SHOVEL" in mydict: return mydict["SHOVEL"]

    else:
        for elem in input_:
            if "SHOVEL" in elem: key = (elem.split(" ")[-1]); coord = (elem.split(" from")[0].replace("+","").split("is ")[-1]).split(","); x,y = int(coord[0]), int(coord[1])
            if print_: print((x,y))
            if key in mydict:
                print(mydict[key])
                x_key, y_key = (mydict[key])
                # if print_: print((x_key,y_key))
                return ((x_key+x, y_key+y))

answer = part1(input_, print_=False)
# print(answer)

# ------------------ Part 2 ------------------
def decrease_input_list():
    print(len(input_))
    mydict = create_dict(input_)
    to_pop = []
    for i in to_pop[::-1]: input_.pop(i)
    for i,elem in enumerate(input_):
        if "is at" in elem: to_pop.append(i)

    for i,elem in enumerate(input_):
        if "is at" not in elem:
            letter_in_dict = elem.split(" is ")[-1].split(" ")[-1]
            if letter_in_dict in mydict and "between" not in elem:
                elem = elem.split(" is "); new_letter = elem[0]
                if new_letter not in mydict: to_pop.append(i)

            elif letter_in_dict in mydict and "between" in elem:
                other_in_dict_letter = elem.split(" is between ")[1].split(" and "  )[0]
                if other_in_dict_letter in mydict: to_pop.append(i)

    for i in sorted(to_pop)[::-1]:
        input_.pop(i)
    return input_

def looking_for(input_, particular_key="X"):
    for elem in input_:
        if particular_key in elem: return elem

def equation_for_X_spot(input_, particular_key):
    elem = looking_for(input_, particular_key)
    elem = elem.split(" ")
    a, b, X = elem[0], elem[-3], elem[-1]
    print(f"X_x = 2 * ({a}_x) - {b}_x")
    print(f"X_y = 2 * ({a}_y) - {b}_y")
    return a,b

mydict = create_dict(input_)
a,b = equation_for_X_spot(input_, "X")

try: print(mydict[a]);print(mydict[b])
except KeyError: print(f"{a} not found in mydict"); print(f"{b} not found in mydict")

print()
print(looking_for(input_, a))
a,b = equation_for_X_spot(input_, a)
try: print(mydict[a]);print(mydict[b])
except KeyError: print(f"{a} not found in mydict"); print(f"{b} not found in mydict")
