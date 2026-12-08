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

def find_edges(mydict):
    edges_of_my_squares = []
    for elem in mydict:
        if len(mydict[elem]) == 2: edges_of_my_squares.append(elem)
    return edges_of_my_squares

def fill_in_entire_grid(mydict):
    # find edges in my square
    edges_of_my_squares = find_edges(mydict)

    # find sides of longueur & largeur of my square, considering its a square --> longueur = largeur
    len_of_side_of_my_square = int(math.sqrt(len(mydict)))

    # build my empty grid
    grid = build_edges_of_grid(len_of_side_of_my_square, edges_of_my_squares)

    # add to my grid the first square at 1 edge
    first_edge = edges_of_my_squares[0]
    a,b = mydict[first_edge]
    fill_in_square(grid, mydict, a, b, first_edge, pos_first_edge=(0,0), in_square=True)

    # then build the first 2 rows of that grid
    a, b = 1,0
    first_two_rows(mydict, grid, a, b, len_of_side_of_my_square)
    fill_in_square(grid, mydict, grid[a-1][b], grid[a][b+1], first_edge=grid[a-1][b+1], pos_first_edge=(a-1,b+1), in_square=False) #(1,2)

    # filling in all the grid, except for the last colum
    b = 1
    while b != 39:
        a,b = 0,b
        fill_in_square(grid, mydict, grid[a+1][b], grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
        for a in range(1,len_of_side_of_my_square): fill_in_square(grid, mydict, grid[a][b], grid[a-1][b+1], first_edge=grid[a-1][b], pos_first_edge=(a-1,b), in_square=True)
        a = 0; b+= 1; fill_in_square(grid, mydict, grid[a+1][b], grid[a][b-1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=False)

    # filling in the last column
    a = 0; b = len_of_side_of_my_square-2
    while a != len_of_side_of_my_square-1:
        fill_in_square(grid, mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
        a+=1

    return grid, len_of_side_of_my_square

def part1(input_):
    mydict = create_dict(input_, reverse=True)
    grid, len_of_side_of_my_square = fill_in_entire_grid(mydict)
    return (grid[int(len_of_side_of_my_square/2)][int(len_of_side_of_my_square/2)])

print(part1(input_))


# --------------------------- Part 2 ---------------------------











"""
note to myself:
(x,y) --> je descends (x) et ensuite je vais à droite (y)
"""
