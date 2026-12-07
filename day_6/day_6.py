import math

input_="puzzle_input"
# input_ = "example"
input_ = open(f"day_6/{input_}.txt", "r").read().split()

def create_dict(input_, reverse=False):
    all_links = []
    for elem in input_:
        if "," in elem:
            a, b = (elem.split("-"))
            for el in b.split(','): all_links.append("".join([a,"-",el]))
        else: all_links.append(elem)

    all_links_both_ways = []
    for elem in (all_links):
        a,b = elem.split("-"); a, b = int(a), int(b)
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

def build_edges_of_grid(len_of_side_of_my_square, edges_of_my_squares):
    grid = []
    for _ in range(len_of_side_of_my_square): grid.append([""]*len_of_side_of_my_square)
    grid[0][0] = edges_of_my_squares[0]
    return grid

def return_elem(mydict, a, b, first_edge, in_square=True):
    if in_square:
        for elem in mydict[a]:
            if elem in mydict[b] and elem != first_edge: return (elem)
    else:
        for elem in mydict[first_edge]:
            if elem != a and elem != b: return (elem)

def fill_in_square(grid, mydict, a, b, first_edge, in_square, pos_first_edge, going_down=False):
    elem = return_elem(mydict, a, b, first_edge=first_edge, in_square=in_square)
    pos_X, pos_Y = pos_first_edge
    if in_square:
        if grid[pos_X][pos_Y] =="": grid[pos_X].pop(pos_Y); grid[pos_X].insert(pos_Y, first_edge)
        if grid[pos_X][pos_Y+1] =="": grid[pos_X].pop(pos_Y+1); grid[pos_X].insert(pos_Y+1, a)
        if grid[pos_X+1][pos_Y] =="": grid[pos_X+1].pop(pos_Y); grid[pos_X+1].insert(pos_Y, b)

        grid[pos_X+1].pop(pos_Y+1)
        grid[pos_X+1].insert(pos_Y+1, elem)

    else:
        if grid[pos_X][pos_Y+1] =="": grid[pos_X].pop(pos_Y+1); grid[pos_X].insert(pos_Y+1, elem)
        if going_down: grid[pos_X+1].pop(pos_Y); grid[pos_X+1].insert(pos_Y, elem)

    return elem

def first_two_rows(mydict, grid, a, b, len_of_side_of_my_square):
    while a != len_of_side_of_my_square-1:
        fill_in_square(grid, mydict, grid[b+a-1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False, going_down=True)
        fill_in_square(grid, mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
        a+=1

# slowly implementing res
mydict = create_dict(input_, reverse=True)
edges_of_my_squares = []
for elem in mydict:
    if len(mydict[elem]) == 2: edges_of_my_squares.append(elem)

len_of_side_of_my_square = int(math.sqrt(len(mydict)))
grid = build_edges_of_grid(len_of_side_of_my_square, edges_of_my_squares)

first_edge = edges_of_my_squares[0]
a,b = mydict[first_edge]

fill_in_square(grid, mydict, a, b, first_edge, pos_first_edge=(0,0), in_square=True)

a, b = 1,0
first_two_rows(mydict, grid, a, b, len_of_side_of_my_square)
fill_in_square(grid, mydict, grid[a-1][b], grid[a][b+1], first_edge=grid[a-1][b+1], pos_first_edge=(a-1,b+1), in_square=False) #(1,2)

def one_round_more(a,b, grid, mydict, len_of_side_of_my_square):
    while a != len_of_side_of_my_square-1:
        fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
        a += 1

a,b = 0,1
one_round_more(a,b, grid, mydict, len_of_side_of_my_square)
fill_in_square(grid, mydict, grid[a][b], grid[a][b], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=False)

a,b = 0,2
one_round_more(a,b, grid, mydict, len_of_side_of_my_square)
fill_in_square(grid, mydict, grid[a+1][b+1], grid[a][b], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=False)

a,b = 0,3
one_round_more(a,b, grid, mydict, len_of_side_of_my_square)
fill_in_square(grid, mydict, grid[a+2][b+1], grid[a][b], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=False)

a,b = 0,4
one_round_more(a,b, grid, mydict, len_of_side_of_my_square)
fill_in_square(grid, mydict, grid[a+1][b+1], grid[a][b], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=False)

a,b = 0,5
one_round_more(a,b, grid, mydict, len_of_side_of_my_square)
fill_in_square(grid, mydict, grid[a+1][b+1], grid[a][b], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=False)

a,b = 0,6
one_round_more(a,b, grid, mydict, len_of_side_of_my_square)
fill_in_square(grid, mydict, grid[a+1][b+1], grid[a][b], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=False)

a,b = 0,7
one_round_more(a,b, grid, mydict, len_of_side_of_my_square)
fill_in_square(grid, mydict, grid[a+1][b+1], grid[a][b], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=False)

a,b = 0,8
one_round_more(a,b, grid, mydict, len_of_side_of_my_square)
fill_in_square(grid, mydict, grid[a+1][b+1], grid[a][b], first_edge=grid[a][b+1], pos_first_edge=(a,b+1), in_square=False)

# ------
a,b = 0,9
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,10
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,10
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,11
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,11
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,12
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)
# -------------
a,b = 0,12
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,13
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,13
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,14
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,14
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,15
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,15
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,16
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,16
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,17
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,17
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,18
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,18
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,19
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,19
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,20
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,20
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,21
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,21
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,22
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,22
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,23
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,23
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,24
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,24
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,25
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,25
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,26
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,26
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,27
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,27
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,28
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,28
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,29
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,29
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,30
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,30
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,31
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,31
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,32
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,32
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,33
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,33
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,34
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,34
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,35
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,35
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,36
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,36
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,37
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,37
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,38
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

# -------------
a,b = 0,38
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

a,b = 0,39
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)
## -------------
a,b = 0,39
fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)

a = 2
for a in range(2,len_of_side_of_my_square-1):
    fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
    a+=1

# fill_in_square(grid, mydict, grid[9][40], grid[10][39], first_edge=grid[9][39], pos_first_edge=(9,39), in_square=True)
# fill_in_square(grid, mydict, grid[9][40], grid[10][39], first_edge=grid[9][39], pos_first_edge=(9,39), in_square=True)

print(grid[int(len_of_side_of_my_square/2)][int(len_of_side_of_my_square/2)])

"""
note to myself:
(x,y) --> je descends (x) et ensuite je vais à droite (y)
"""

# Logique à la main


# 280 — 292 — 471 —  390 — 1084— 1053
# 930 — 384 —1066 — 1654 — 898 — 1586
# 1448 — 242 —1375 —1650 — 957 — 121
#1631 —1202 — 847 — 761  — 309 — 1354
#657 — 1177 — 607 — 481  — 1585—
