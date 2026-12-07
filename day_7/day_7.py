from pprint import pprint

input_="puzzle_input"

# input_="example"
input_ = open(f"day_7/{input_}.txt", "r").read().split("\n")[:-1]
print(len(input_))

def create_dict(input_):
    mydict = {}
    for i, elem in enumerate(input_):
        if "is at" in elem:
            letter, coords = elem.split(" is at "); x,y = coords.split(","); mydict[letter] = (int(x), int(y)); input_.pop(i)
    return mydict

def implement_dict(input_, mydict):
    for i,elem in enumerate(input_):
        if "is at" not in elem:
            letter_in_dict = elem.split(" is ")[-1][-1]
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
                other_in_dict_letter = elem[1].split(" and ")[0]

                if other_in_dict_letter in mydict:
                    new_letter = elem[0]
                    x_1, y_1 = mydict[letter_in_dict]
                    x_2, y_2 = mydict[other_in_dict_letter]

                    mydict[new_letter] = (int((x_1+x_2)/2),int((y_1+y_2)/2))
                    input_.pop(i)
    return (mydict)

mydict = create_dict(input_)
while "SHOVEL" not in mydict:
    length = len(mydict)
    mydict = implement_dict(input_, mydict)
    if len(mydict) == length:
        break

pprint(mydict)
print()
print((input_)[:10])
