import math

input_="puzzle_input"
# input_ = "example"
input_ = open(f"day_6/{input_}.txt", "r").read().split()

def create_dict(input_, reverse=False):
    all_links = []
    for elem in input_:
        if "," in elem:
            a, b = (elem.split("-"))
            for el in b.split(','):
                all_links.append("".join([a,"-",el]))
        else:
            all_links.append(elem)

    all_links_both_ways = []
    for elem in (all_links):
        a,b = elem.split("-")
        a, b = int(a), int(b)
        all_links_both_ways.append((a,b))

    mydict = {}
    for elem in all_links_both_ways:
        a,b = elem
        if a not in mydict: mydict[a] = [b]
        else: mydict[a].append(b)

        if reverse:
            if b not in mydict: mydict[b] = [a]
            else: mydict[b].append(a)

    return mydict

def count_occurrences_per_key_in_mydict(mydict):
    counts_mydict = {}
    for elem in mydict:
        counts_mydict[elem] = len(mydict[elem])
    return counts_mydict

def print_grid(grid):
    for gr in grid:
        print(gr)

def build_edges_of_grid(len_of_side_of_my_square):
    grid = []
    for _ in range(len_of_side_of_my_square): grid.append([""]*len_of_side_of_my_square)
    grid[0][0] = edges_of_my_squares[0]
    return grid


mydict = create_dict(input_, reverse=True)
counts_mydict = count_occurrences_per_key_in_mydict(mydict)
# print(len(mydict))
# print()

edges_of_my_squares = []
for elem in mydict:
    if len(mydict[elem]) == 2:
        edges_of_my_squares.append(elem)

len_of_side_of_my_square = int(math.sqrt(len(mydict)))

grid = build_edges_of_grid(len_of_side_of_my_square)
# print(mydict)
# print()
# print(edges_of_my_squares)
# print()

# first_edge = 7
# a,b = (mydict[first_edge])

def return_elem(mydict, a, b, first_edge, in_square=True):
    if in_square:
        for elem in mydict[a]:
            if elem in mydict[b] and elem != first_edge:
                return (elem)
    else:
        for elem in mydict[first_edge]:
            if elem != a and elem != b:
                return (elem)

def fill_in_square(mydict, a, b, first_edge, in_square, pos_first_edge, going_down=False):
    elem = return_elem(mydict, a, b, first_edge=first_edge, in_square=in_square)
    # print("return", elem)
    pos_X, pos_Y = pos_first_edge

    if in_square:
        if grid[pos_X][pos_Y] =="":
            grid[pos_X].pop(pos_Y)
            grid[pos_X].insert(pos_Y, first_edge)

        if grid[pos_X][pos_Y+1] =="":
            grid[pos_X].pop(pos_Y+1)
            grid[pos_X].insert(pos_Y+1, a)

        if grid[pos_X+1][pos_Y] =="":
            grid[pos_X+1].pop(pos_Y)
            grid[pos_X+1].insert(pos_Y, b)

        grid[pos_X+1].pop(pos_Y+1)
        grid[pos_X+1].insert(pos_Y+1, elem)
        # print("elem stays", elem)

    else:
        if grid[pos_X][pos_Y+1] =="":
            grid[pos_X].pop(pos_Y+1)
            grid[pos_X].insert(pos_Y+1, elem)
        if going_down:
            grid[pos_X+1].pop(pos_Y)
            grid[pos_X+1].insert(pos_Y, elem)


    return elem


first_edge = edges_of_my_squares[0]
a,b = mydict[first_edge]
print(first_edge, a, b)
print()
res1 = fill_in_square(mydict, a, b, first_edge, pos_first_edge=(0,0), in_square=True)

res2 = fill_in_square(mydict, grid[0][0], grid[1][1], first_edge=grid[0][1], pos_first_edge=(0,1), in_square=False) #(1,2)
res3 = fill_in_square(mydict, a=grid[1][1], b=grid[0][2], first_edge=grid[0][1], pos_first_edge=(0,1), in_square=True)

a, b = 1,0
res4 = fill_in_square(mydict, grid[b+0][b], grid[a][a], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
elem = fill_in_square(mydict, a=grid[a+1][b], b=grid[a+0][a], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
elem = fill_in_square(mydict, a=grid[a+1][a], b=grid[a+0][a+1], first_edge=grid[a][a], pos_first_edge=(a,a), in_square=True)

a+=1
elem = fill_in_square(mydict, a=grid[b+a-1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
elem = fill_in_square(mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
elem = fill_in_square(mydict, a=grid[a+1][b+1], b=grid[a][a], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=True)

a+=1
elem = fill_in_square(mydict, a=grid[b+a-1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
elem = fill_in_square(mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
elem = fill_in_square(mydict, a=grid[a+1][b+1], b=grid[a][b+2], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=True)

a+=1
elem = fill_in_square(mydict, a=grid[b+a-1][b], b=grid[a+1][b], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
elem = fill_in_square(mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
elem = fill_in_square(mydict, a=grid[a+1][b+1], b=grid[a][b+2], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=True)

# le reste est faux pour l'instant
# a+=1
# elem = fill_in_square(mydict, a=grid[b+a-1][b], b=grid[a+1][b], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
# elem = fill_in_square(mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
# elem = fill_in_square(mydict, a=grid[a+1][b+1], b=grid[a][b+2], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=True)

# a+=1
# elem = fill_in_square(mydict, a=grid[b+a-1][b], b=grid[a+1][b], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
# elem = fill_in_square(mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
# elem = fill_in_square(mydict, a=grid[a+1][b+1], b=grid[a][b+2], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=True)

# a+=1
# elem = fill_in_square(mydict, a=grid[b+a-1][b], b=grid[a+1][b], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
# elem = fill_in_square(mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
# elem = fill_in_square(mydict, a=grid[a+1][b+1], b=grid[a][b+2], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=True)

# a+=1
# elem = fill_in_square(mydict, a=grid[b+a-1][b], b=grid[a+1][b], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
# elem = fill_in_square(mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
# elem = fill_in_square(mydict, a=grid[a+1][b+1], b=grid[a][b+2], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=True)

# a+=1
# elem = fill_in_square(mydict, a=grid[b+a-1][b], b=grid[a+1][b], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
# elem = fill_in_square(mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
# elem = fill_in_square(mydict, a=grid[a+1][b+1], b=242, first_edge=382, pos_first_edge=(a,b+1), in_square=True)

# a+=1
# elem = fill_in_square(mydict, a=grid[b+4][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
# elem = fill_in_square(mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
# elem = fill_in_square(mydict, a=grid[a+1][b+1], b=grid[a][b+2], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=True)



"""
note to myself:
(x,y) --> je descends (x) et ensuite je vais à droite (y)
"""

# before
# res1 = fill_in_square(mydict, a, b, first_edge, pos_first_edge=(0,0), in_square=True)
# res2 = fill_in_square(mydict, first_edge, res1, first_edge=a, pos_first_edge=(0,1), in_square=False)
# res3 = fill_in_square(mydict, a=res1, b=res2, first_edge=a, pos_first_edge=(0,1), in_square=True)
# res4 = fill_in_square(mydict, first_edge, res1, first_edge=b, pos_first_edge=(1,0), in_square=False, going_down=True)
# elem = fill_in_square(mydict, a=res4, b=res1, first_edge=b, pos_first_edge=(1,0), in_square=True)
# elem = fill_in_square(mydict, a=1066, b=242, first_edge=384, pos_first_edge=(1,1), in_square=True)
# elem = fill_in_square(mydict, a=292, b=1066, first_edge=471, pos_first_edge=(2,0), in_square=False, going_down=True)
# elem = fill_in_square(mydict, a=1066, b=390, first_edge=471, pos_first_edge=(2,0), in_square=True)
# elem = fill_in_square(mydict, a=1066, b=242, first_edge=384, pos_first_edge=(1,1), in_square=True)
# elem = fill_in_square(mydict, a=1375, b=1654, first_edge=1066, pos_first_edge=(2,1), in_square=True)
# elem = fill_in_square(mydict, a=471, b=1654, first_edge=390, pos_first_edge=(3,0), in_square=False, going_down=True)
# elem = fill_in_square(mydict, a=1084, b=1654, first_edge=390, pos_first_edge=(3,0), in_square=True)
# elem = fill_in_square(mydict, a=898, b=1650, first_edge=1654, pos_first_edge=(3,1), in_square=True)


print('el', elem)

print(grid[0])
print(grid[1])
print(grid[2])
print(grid[3])
print(grid[4])
print(grid[5+0])
print(grid[5+1])
print(grid[5+2])
print(grid[5+3])
print(grid[5+4])
print(grid[10+0])
print(grid[10+1])
print(grid[10+2])
print(grid[10+3])
print(grid[10+4])

# print(return_elem(mydict, 1448, 384, first_edge=930))



# Logique à la main

# 280 — 292 — 471 —  390 — 1084— 1053
# 930 — 384 —1066 — 1654 — 898 — 1586
# 1448 — 242 —1375 —1650 — 957 — 121
#1631 —1202 — 847 — 761  — 309 — 1354
#657 — 1177 — 607 — 481  — 1585—



















def example_solution(reverse=True):
    mydict = create_dict(input_, reverse)
    # print()
    counts_mydict = count_occurrences_per_key_in_mydict(mydict)
    # print(sorted(counts_mydict.items()))
    # print()
    max = 0
    center_int = []
    for k,v in counts_mydict.items():
        if v > max:
            max = v
            if center_int == []:
                center_int.append(k)
            else:
                center_int.pop(0)
                center_int.append(k)
        elif v == max:
            center_int.append(k)

    print(max, (center_int))

# example_solution()
