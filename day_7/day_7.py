from pprint import pprint

input_="puzzle_input"

# input_="example"
input_ = open(f"day_7/{input_}.txt", "r").read().split("\n")[:-1]

def create_dict(input_):
    mydict = {}
    for i, elem in enumerate(input_):
        # split_ = elem.split(" ")
        # if split_[2] == "at":
        if "at" in elem:
            letter, coords = elem.split(" is at ")
            # print(elem)
            x,y = coords.split(",")
            mydict[letter] = (int(x), int(y))
            input_.pop(i)
    print(len(mydict))
    return mydict

def implement_dict(input_, mydict):
    for i,elem in enumerate(input_):
        if "is at" not in elem:
            letter_in_dict = elem.split(" is ")[-1].split(" ")[-1]
            if letter_in_dict in mydict and "between" not in elem:
                elem = elem.split(" is ")
                el = elem[1].split(" from ")
                elem.pop(-1)

                coords = el[0].replace("+","").split(",")
                x,y = ((coords[0], coords[1]))
                x,y = int(x), int(y)
                elem.append((x,y))
                elem.append(el[1])

                new_letter = elem[0]
                if new_letter not in mydict:
                    mydict[new_letter] = (mydict[letter_in_dict][0] + x, mydict[letter_in_dict][1] + y)
                    input_.pop(i)
            elif letter_in_dict in mydict and "between" in elem:
                elem = elem.split(" is between ")
                # print(elem)
                other_in_dict_letter = elem[1].split(" and ")[0]
                # print(other_in_dict_letter, letter_in_dict)

                if other_in_dict_letter in mydict:
                    new_letter = elem[0]
                    x_1, y_1 = mydict[letter_in_dict]
                    x_2, y_2 = mydict[other_in_dict_letter]

                    mydict[new_letter] = (((x_1+x_2)/2),((y_1+y_2)/2))
                    input_.pop(i)
    return (mydict)

def part1(input_, print_=False):
    mydict = create_dict(input_)
    c = 0
    while "SHOVEL" not in mydict:
        length = len(mydict)
        mydict = implement_dict(input_, mydict)
        if len(mydict) == length:
            c+=1
            if c == 5:
                break

    if print_: pprint(mydict)
    if print_: print()

    if "SHOVEL" in mydict:
        return mydict["SHOVEL"]

    else:
        for elem in input_:
            if "SHOVEL" in elem:
                key = (elem.split(" ")[-1])
                print((elem,key))
                coord = (elem.split(" from")[0].replace("+","").split("is ")[-1]).split(",")
                x,y = int(coord[0]), int(coord[1])
                if print_: print((x,y))
                if key in mydict:
                    x_key, y_key = (mydict[key])
                    if print_: print((x_key,y_key))
                    return ((x_key+x, y_key+y))
                else:
                    print("FWSPST" in mydict)
                    print(elem)
                    print(len(input_))
                    # print()
                    # print(input_)

answer = part1(input_, print_=False)
print(answer)

# (15393, 19527) That's not the right answer.
