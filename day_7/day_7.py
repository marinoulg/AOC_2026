from pprint import pprint

input_="puzzle_input"
# input_="example"
input_ = open(f"day_7/{input_}.txt", "r").read().split("\n")[:-1]

def create_dict(input_):
    mydict = {}
    for elem in input_:
        if "is at" in elem: letter, coords = elem.split(" is at "); x,y = coords.split(","); mydict[letter] = (int(x), int(y))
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
    return (mydict)

def part1(input_, print_=False):
    mydict = create_dict(input_)
    c = 0
    while "SHOVEL" not in mydict:
        length = len(mydict); mydict = implement_dict(input_, mydict)
        if len(mydict) == length: c+=1
        if c == 10: break

    if print_: pprint(mydict)
    if print_: print()

    if "SHOVEL" in mydict: return mydict["SHOVEL"]

    else:
        for elem in input_:
            if "SHOVEL" in elem: key = (elem.split(" ")[-1]); coord = (elem.split(" from")[0].replace("+","").split("is ")[-1]).split(","); x,y = int(coord[0]), int(coord[1])
            if print_: print((x,y))
            if key in mydict:
                x_key, y_key = (mydict[key])
                if print_: print((x_key,y_key))
                return ((x_key+x, y_key+y))

answer = part1(input_, print_=True)
print(answer)
