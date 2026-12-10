import pandas as pd
from pprint import pprint

input_="example"
input_ = open(f"day_9/{input_}.txt", "r").read().split()
print(input_)

"""
F connects to the tile below it and the tile to the right.
7 connects to the tile below it and the tile to the left.
L connects to the tile above it and the tile to the right.
J connects to the tile above it and the tile to the left.
"""

def print_grid(grid):
    for elem in grid:
        print("".join(elem))

def build_edges_of_grid(len_of_side_of_my_square):
    grid = []
    for _ in range(len_of_side_of_my_square): grid.append(["."]*len_of_side_of_my_square)
    grid[0][0] = "F"

    grid[0][len_of_side_of_my_square-1] = "7"
    # if grid[1][len_of_side_of_my_square-1] == ".": grid[1][len_of_side_of_my_square-1] = "|"
    # if grid[0][len_of_side_of_my_square-2] != "J": grid[0][len_of_side_of_my_square-2] = "-"

    grid[len_of_side_of_my_square-1][len_of_side_of_my_square-1] = "J"
    # if grid[len_of_side_of_my_square-2][len_of_side_of_my_square-1] != "J": grid[len_of_side_of_my_square-2][len_of_side_of_my_square-1] = "|"
    # if grid[len_of_side_of_my_square-1][len_of_side_of_my_square-2] != "L": grid[len_of_side_of_my_square-1][len_of_side_of_my_square-2] = "-"

    grid[len_of_side_of_my_square-1][0] = "L"

    return grid

def get_coordinates(input_, exclude_char=False):
    coordinates = {}
    for i,elem in enumerate(input_):
        for j,char in enumerate(elem):
            if exclude_char:
                if char not in exclude_char:
                    if char not in coordinates: coordinates[char] = [(i,j)]
                    elif (i,j) in coordinates[char]: next
                    else: coordinates[char].append((i,j))
            else:
                if char not in coordinates: coordinates[char] = [(i,j)]
                elif (i,j) in coordinates[char]: next
                else: coordinates[char].append((i,j))

    return coordinates

def get_coordinates_plus_1(input_, exclude_char=False):
    coordinates = {}
    for i,elem in enumerate(input_):
        for j,char in enumerate(elem):
            if exclude_char:
                if char not in exclude_char:
                    if char not in coordinates: coordinates[char] = [(i+1,j)]
                    elif (i+1,j) in coordinates[char]: next
                    else: coordinates[char].append((i+1,j))
            else:
                if char not in coordinates: coordinates[char] = [(i+1,j)]
                elif (i+1,j) in coordinates[char]: next
                else: coordinates[char].append((i+1,j))

    return coordinates

def add_coorect_tiles_to_edges(coordinates, edges_of_my_squares):
    if "F" in coordinates: coordinates["F"].append(edges_of_my_squares[0])
    else: coordinates["F"] = [edges_of_my_squares[0]]

    if "7" in coordinates: coordinates["7"].append(edges_of_my_squares[1])
    else: coordinates["7"] = [edges_of_my_squares[1]]

    if "L" in coordinates: coordinates["L"].append(edges_of_my_squares[2])
    else: coordinates["L"]= [edges_of_my_squares[2]]

    if "J" in coordinates: coordinates["J"].append(edges_of_my_squares[3])
    else: coordinates["J"] = [edges_of_my_squares[3]]
    return coordinates

def build_microsecs_to_print():
    """
    | takes 2 microseconds to print.
    - takes 3 microseconds to print.
    F takes 5 microseconds to print.
    7 takes 7 microseconds to print.
    L takes 11 microseconds to print.
    J takes 13 microseconds to print.
    """

    microsecs_to_print = {}
    microsecs_to_print["|"] = 2
    microsecs_to_print["-"] = 3
    microsecs_to_print["F"] = 5
    microsecs_to_print["7"] = 7
    microsecs_to_print["L"] = 11
    microsecs_to_print["J"] = 13
    return microsecs_to_print

def get_grid(coordinates, len_of_side_of_my_square):
    grid = build_edges_of_grid(len_of_side_of_my_square)
    for key in coordinates:
        if key != ".":
            if len(coordinates[key]) > 1:
                for coord in coordinates[key]:
                    x,y = coord
                    grid[x][y] = key
            else:
                x,y = coordinates[key][0]
                grid[x][y] = key

    # print_grid(grid)

    for key in coordinates:
        if key == "#":
            for elem in coordinates[key]:
                x,y= elem
                if grid[x][y+1] == "." and x == 0: grid[x][y+1] = "F"; coordinates["F"].append((x,y+1))
                if grid[x][y-1] == "." and x == 0: grid[x][y-1] = "7"; coordinates["7"].append((x,y-1))

                if grid[x][y+1] == "." and x == len_of_side_of_my_square-1: grid[x][y+1] = "L"; coordinates["L"].append((len_of_side_of_my_square-1,y+1))
                if grid[x][y-1] == "." and x == len_of_side_of_my_square-1: grid[x][y-1] = "J"; coordinates["J"].append((len_of_side_of_my_square-1,y-1))


    for key in coordinates:
        if key == "F":
            for elem in coordinates[key]:
                x,y= elem
                grid[x][y] = "F"
                if grid[x][y+1] == ".": grid[x][y+1] = "-"
                if (x+1) <= len_of_side_of_my_square-1 and grid[x+1][y] == ".":
                    if (x+2) <= len_of_side_of_my_square-1 and (y == 0 or y==-1):
                        if grid[x+2][y] != "F": grid[x+1][y] = "|"
                        else: grid[x+1][y] = "L"; coordinates["L"].append((x+1,y))
        elif key == "L":
                for elem in coordinates[key]:
                    x,y = elem
                    grid[x][y] = "L"
                    if (x+1) <= len_of_side_of_my_square-1 and grid[x+1][y] == ".":
                        if (x+2) <= len_of_side_of_my_square-1 and (y == 0 or y==-1):
                            if grid[x+2][y] != "L": grid[x+1][y] = "|"
                            else: grid[x+1][y] = "F"; coordinates["F"].append((x+1,y))
                    if grid[x][y+1] == ".": grid[x][y+1] = "-"
        elif key == "J":
                for elem in coordinates[key]:
                    x,y= elem
                    grid[x][y] = "J"
                    if grid[x-1][y] == ".": grid[x-1][y] = "|"
                    if grid[x][y-1] == ".": grid[x][y-1] = "-"
        elif key == "7":
                for elem in coordinates[key]:
                    x,y= elem
                    grid[x][y] = "7"
                    if grid[x][y-1] == ".": grid[x][y-1] = "-"
                    if grid[x+1][y] == ".": grid[x+1][y] = "|"

    print()
    for x,elem in enumerate(grid):
        for y,char in enumerate(elem):
            if char == '-':
                # print((x,y))
                if (y+1) <= len_of_side_of_my_square-1:
                    if (grid[x][y-1] == "F" and grid[x][y+1] == "7") or (grid[x][y-1] == "L" and grid[x][y+1] == "J"): next
                    else: grid[x][y] = "."
                else: grid[x][y] = "."
            if char == '|':
                # print((x,y))
                if (x+1) <= len_of_side_of_my_square-1:
                    if (grid[x-1][y] == "F" and grid[x+1][y] == "L") or (grid[x-1][y] == "7" and grid[x+1][y] == "J"): next
                    else: grid[x][y] = "."
                else: grid[x][y] = "."

            elif char == '.':
                # print((x,y))
                if (x+1) <= len_of_side_of_my_square-1 and (y+1) <= len_of_side_of_my_square-1:
                    if (grid[x+1][y] == "7" and grid[x][y+1] == "F"): grid[x][y] = "J"
                    elif (grid[x][y-1] == "7" and grid[x][y+1] == "F"): grid[x][y] = "L"
                    else: grid[x][y] = "."
                else: grid[x][y] = "."
        # print()
    return grid

def get_printing_time(coordinates,microsecs_to_print):
    printing_time = []
    for k in coordinates:
        for value in coordinates[k]:
            x,y = value
            # print(k, (x,y), f'{microsecs_to_print[k]}*({x}+{y}*{1000})')
            printing_time.append(microsecs_to_print[k]*(x+y*1000))

    return (sum(printing_time))


# ----- understand microsecs_to_print -----
input_tiny = open(f"day_9/example.txt", "r").read().split()
coords_tiny = get_coordinates(input_ = input_tiny, exclude_char=["#", "."])
len_of_side_of_my_square = len(input_tiny[0])
edges_of_my_squares = [(0,0), (0, len_of_side_of_my_square-1),(len_of_side_of_my_square-1,0), (len_of_side_of_my_square-1, len_of_side_of_my_square-1)]
grid = get_grid(coords_tiny, len_of_side_of_my_square)
print(grid)
coordinates = add_coorect_tiles_to_edges(coords_tiny, edges_of_my_squares)
microsecs_to_print = build_microsecs_to_print()
coordinates = get_coordinates_plus_1(grid, exclude_char=["#", "."])
grid = get_grid(coords_tiny, len_of_side_of_my_square)

pprint(coords_tiny)
print()
print_grid(grid)
print()
printing_time = get_printing_time(coords_tiny, microsecs_to_print)
print(printing_time)
