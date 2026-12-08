import math
import pandas as pd
from pprint import pprint

# input_name ="puzzle_input"
input_name = "example"
input_ = open(f"day_6/{input_name}.txt", "r").read().split()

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

# print(part1(input_))


# --------------------------- Part 2 ---------------------------
def fill_in_entire_grid_example(input_):
    mydict = create_dict(input_, reverse=True)
    counts_mydict = count_occurrences_per_key_in_mydict(mydict)
    edges_of_my_squares = find_edges(mydict)
    len_of_side_of_my_square = int(math.sqrt(len(mydict)))
    grid = build_edges_of_grid(len_of_side_of_my_square, edges_of_my_squares)

    first_edge = edges_of_my_squares[0]
    a,b = mydict[first_edge]
    fill_in_square(grid, mydict, a, b, first_edge, pos_first_edge=(0,0), in_square=True)
    a, b = 1,0
    first_two_rows(mydict, grid, a, b, len_of_side_of_my_square)
    fill_in_square(grid, mydict, grid[a-1][b], grid[a][b+1], first_edge=grid[a-1][b+1], pos_first_edge=(a-1,b+1), in_square=False) #(1,2)
    # filling in the last column
    a = 0; b = len_of_side_of_my_square-2
    while a != len_of_side_of_my_square-1:
        fill_in_square(grid, mydict, a=grid[a+1][b], b=grid[a][b+1], first_edge=grid[a][b], pos_first_edge=(a,b), in_square=True)
        a+=1
    return grid

def get_current_coords(grid):
    current_coords = {}
    for i,elem in enumerate(grid):
        for j,num in enumerate(elem):
            current_coords[num] = (i,j)
    return current_coords

def find_where_IDs_1_2_3_are(grid):
    num_ = 1
    for i, elem in enumerate(grid):
        for j,num in enumerate(elem):
            if num == num_:
                x1,y1 = (i,j)
                break
    num_ = 2
    for i, elem in enumerate(grid):
        for j,num in enumerate(elem):
            if num == num_:
                x2, y2 = (i,j)
                break
    num_ = 3
    for i, elem in enumerate(grid):
        for j,num in enumerate(elem):
            if num == num_:
                x3, y3 = (i,j)
                break
    return [(x1,y1), (x2,y2), (x3,y3)]






if input_name == "puzzle_input":
    mydict = create_dict(input_, reverse=True)
    grid, len_of_side_of_my_square = fill_in_entire_grid(mydict)
    new_x1, new_y1 = 47,30
    new_x2, new_y2 = 29,59
    new_x3, new_y3 = 56,35
elif input_name == "example":
    grid = fill_in_entire_grid_example(input_)
    print_grid(grid)
    new_x1, new_y1 = 11,20
    new_x2, new_y2 = 10,22
    new_x3, new_y3 = 12,20

[(x1,y1), (x2,y2), (x3,y3)] = find_where_IDs_1_2_3_are(grid)
# print()
print(f"1 — currently: (x:{x1}, y:{y1}) / need to change to: (x:{new_x1}, y:{new_y1}) --> (x:{new_x1-x1},y:{new_y1-y1})")
print(f"2: — currently: (x{x2}, y:{y2}) / need to change to: (x:{new_x2}, y:{new_y2}) -->  (x:{new_x2-x2},y:{new_y2-y2})")
print(f"3: — currently: (x{x3}, y:{y3}) / need to change to: (x:{new_x3}, y:{new_y3}) -->  (x:{new_x3-x3},y:{new_y3-y3})")

current_coords = get_current_coords(grid)

# # need to know how to change all the coordinates when 1 ID changes coordinates
print()
for elem in current_coords:
    current_coords[elem] = (current_coords[elem][0]+new_x1-x1, current_coords[elem][1]+new_y1-y1)


# adapt indexes and columns to my newly tested indexes' and columns' names
df = pd.DataFrame(grid, index = list(set([elem[0] for elem in current_coords.values()])),
                  columns = list(set([elem[1] for elem in current_coords.values()])))


# Transpose (swap rows and columns):
def transpose_df(df):
     return df.T

# Flip vertically (upside down):
def flip_df_upside_down(df):
    return df.iloc[::-1] # or df.reindex(index=df.index[::-1]))

# Flip horizontally (mirror left-to-right):
def flip_df_left_to_right(df):
    return (df.iloc[:, ::-1])

def flip_df_vertically_and_horizontally(df):
    # Flip horizontally (mirror left-to-right) AND vertically:
    # df_bis = df.iloc[::-1] # Flip vertically first
    return (df.reindex(index=df.index[::-1]).iloc[:, ::-1]) # Then flip horizontally

print()
print((df))
print()
print(transpose_df(df))
print()
print()
print(flip_df_upside_down(df))
print()
print()
print(flip_df_left_to_right(df))
print()
print(flip_df_vertically_and_horizontally(df))
df = flip_df_vertically_and_horizontally(df)
print()

pprint(current_coords)

# from looking at the dfs, the most correct one is flip_df_vertically_and_horizontally(df)
# except that only (x1,y1) are True
# so I am adding +2 to the columns
# df = pd.DataFrame(grid, index = list(set([elem[0] for elem in current_coords.values()])),
#                   columns = )

print()
df.columns = list(set([elem[1]+2 for elem in current_coords.values()]))

# I see that I want to flip the df like a crepe, aka 1. from left to right, 2. from up to down, and 3. from right to left
# the easiest way to do it in terms of indexes, is to change the indexes
df.index = sorted(list(set([elem[0] for elem in current_coords.values()])))
print(df)
# know we have the correct answer

"""
note to myself:
(x,y) --> je descends (x) et ensuite je vais à droite (y)


note 2:
au lieu de flip df "à l'oeil", utiliser ce morceau de code, adapté à df

num_1, num_2, num_3 = 1,2,3
if current_coords[num_1] == (new_x1, new_y1):
    print("True for (x1,y1)")
    if current_coords[num_2] == (new_x2, new_y2):
        print("True for (x2,y2)")
        if current_coords[num_3] == (new_x3, new_y3):
            print("True for (x3,y3)")
"""
