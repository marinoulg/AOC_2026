import pandas as pd
from pprint import pprint

def print_grid(grid):
    for elem in grid:
        print(" ".join(elem))

def build_edges_of_grid(len_of_side_of_my_square):
    grid = []
    for _ in range(len_of_side_of_my_square): grid.append(["."]*len_of_side_of_my_square)
    grid[0][0] = "F"
    grid[0][len_of_side_of_my_square-1] = "7"
    grid[len_of_side_of_my_square-1][len_of_side_of_my_square-1] = "J"
    grid[len_of_side_of_my_square-1][0] = "L"

    return grid

def get_coordinates(input_, exclude_char=[]):
    coordinates = {}
    for i,elem in enumerate(input_):
        for j,char in enumerate(elem):
            if exclude_char != []:
                if char not in exclude_char:
                    if char not in coordinates: coordinates[char] = [(i,j)]
                    # elif (i,j) in coordinates[char]: next
                    else: coordinates[char].append((i,j))
            else:
                if char not in coordinates: coordinates[char] = [(i,j)]
                elif (i,j) in coordinates[char]: next
                else: coordinates[char].append((i,j))

    return coordinates

def add_correct_tiles_to_edges(coordinates, edges_of_my_squares):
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
                if grid[x][y-1] == "." and x == len_of_side_of_my_square-1 and "J" in coordinates: grid[x][y-1] = "J"; coordinates["J"].append((len_of_side_of_my_square-1,y-1))


    for key in coordinates:
        if key == "F":
            for elem in coordinates[key]:
                x,y= elem
                grid[x][y] = "F"
                if (y+1)<= len_of_side_of_my_square-1 and grid[x][y+1] == ".": grid[x][y+1] = "-"
                if (x+1)<= len_of_side_of_my_square-1 and grid[x+1][y] == ".": grid[x+1][y] = "|"
                if (x+1) <= len_of_side_of_my_square-1 and grid[x+1][y] == ".":
                    if (x+2) <= len_of_side_of_my_square-1 and (y == 0 or y==-1):
                        if grid[x+2][y] != "F": grid[x+1][y] = "|"
                        else: grid[x+1][y] = "L"; coordinates["L"].append((x+1,y))

        elif key == "L":
            for elem in coordinates[key]:
                x,y = elem
                grid[x][y] = "L"
                if (y+1)<= len_of_side_of_my_square-1 and grid[x][y+1] == ".": grid[x][y+1] = "-"
                if (x-1)<= len_of_side_of_my_square-1 and (x-1) > -1 and grid[x-1][y] == ".": grid[x-1][y] = "|"
                if (x+1) <= len_of_side_of_my_square-1 and grid[x+1][y] == ".":
                    if (x+2) <= len_of_side_of_my_square-1 and (y == 0 or y==-1):
                        if grid[x+2][y] != "L": grid[x+1][y] = "|"
                        else: grid[x+1][y] = "F"; coordinates["F"].append((x+1,y))

        elif key == "J":
            for elem in coordinates[key]:
                x,y= elem
                grid[x][y] = "J"
                if (x-1)<= len_of_side_of_my_square-1 and (x-1) > -1 and grid[x-1][y] == ".": grid[x-1][y] = "|"
                if (y-1)<= len_of_side_of_my_square-1 and (y-1) > -1 and grid[x][y-1] == ".": grid[x][y-1] = "-"
        elif key == "7":
            for elem in coordinates[key]:
                x,y= elem
                grid[x][y] = "7"
                if (y-1)<= len_of_side_of_my_square-1 and (y-1) > -1 and grid[x][y-1] == ".": grid[x][y-1] = "-"
                if (x+1)<= len_of_side_of_my_square-1 and grid[x+1][y] == ".": grid[x+1][y] = "|"

    return grid

def get_printing_time(coordinates, microsecs_to_print):
    printing_time = []
    for k in coordinates:
        for value in coordinates[k]:
            x,y = value
            # print(k, (x,y), f'{microsecs_to_print[k]}*({x}+{y}*{1000})')
            printing_time.append(microsecs_to_print[k]*(x+1+y*1000))

    return (sum(printing_time))

def get_deducted_tiles(coordinates, len_of_side_of_my_square, grid):
    for key in coordinates:
        for elem in coordinates[key]:
            x,y= elem
            if (x+1)<= len_of_side_of_my_square-1 and grid[x+1][y]=="|" \
                and grid[x][y]=="-" and grid[x][y+1] != "7": grid[x][y] = "7"

            if (x+1)<= len_of_side_of_my_square-1 and grid[x+1][y]=="|" \
                and grid[x][y]=="-" and grid[x][y+1] != "F" and grid[x][y-1] != "-": grid[x][y] = "F"

            # if (y-1)<= len_of_side_of_my_square-1 and (y-1) > -1 \
            #     and (x-1)<= len_of_side_of_my_square-1 and (x-1) > -1 \
            #         and grid[x][y-1] == "-" and grid[x-1][y] == "|" \
            #             and grid[x][y]==".": grid[x][y] = "J"

            # if (x+1)<= len_of_side_of_my_square-1 and (y+1)<= len_of_side_of_my_square-1 and \
            #     grid[x][y]=="." and grid[x][y+1]=="-" and grid[x+1][y]=="|": grid[x][y]="F"

            # if (x-1)<= len_of_side_of_my_square-1 and (x-1) > -1 and \
            #     (y-1)<= len_of_side_of_my_square-1 and (y-1) > -1 and \
            #         grid[x][y] == "#" and grid[x-1][y-1] == "L": grid[x][y-1] = "7"

            # if grid[x][y] == "." and (y-1)<= len_of_side_of_my_square-1 and \
            #     grid[x][y-1] =="-" and (y-1) > -1 and (y+1)<= len_of_side_of_my_square-1 \
            #         and grid[x][y+1] == "-": grid[x][y] = "-"

            if grid[x][y] == "." and (x-1)<= len_of_side_of_my_square-1 and (x-1) > -1 and\
                (y+1)<= len_of_side_of_my_square-1 and grid[x-1][y] == "|" \
                    and grid[x][y+1] == "-": grid[x][y] = "L"

            if grid[x][y] == "L" and (y-1)<= len_of_side_of_my_square-1 and (y-1) > -1 and\
                (x-1)<= len_of_side_of_my_square-1 and (x-1) > -1 and\
                    grid[x-1][y-1] == ".": grid[x-1][y+1] = "L"

            if y == 0 and grid[x][y]== "." and (x-1)<= len_of_side_of_my_square-1 and (x-1) > -1 and \
                (x+1)<= len_of_side_of_my_square-1 and grid[x-1][y] == "F" \
                    and grid[x+1][y] == "F": grid[x][y] = "L"

            if y==0 and grid[x][y]=="F" and (x+2)<= len_of_side_of_my_square-1 and grid[x+2][y] == "F": grid[x+1][y] = "L"
            if y==len_of_side_of_my_square-1 and grid[x][y]=="7" and (x+2)<= len_of_side_of_my_square-1 and grid[x+2][y] == "7": grid[x+1][y] = "J"

            # Cleaning up
            if grid[x][y] == "F" and (x+2)<= len_of_side_of_my_square-1 and grid[x+2][y] == "F" and y != 0: grid[x+1][y] = "."
            if grid[x][y] == "-" and (y == 0 or y == len_of_side_of_my_square-1): grid[x][y] = "."
            if grid[x][y] == "-" and (y == 0 or y == len_of_side_of_my_square-1): grid[x][y] = "."
            if grid[x][y] == "|" and (x == 0 or x == len_of_side_of_my_square-1): grid[x][y] = "."

    return grid

def part1(input_name="example"):
    input_ = open(f"day_9/{input_name}.txt", "r").read().split()
    print(input_)

    len_of_side_of_my_square = len(input_[0])
    edges_of_my_squares = [(0,0), (0, len_of_side_of_my_square-1),
                        (len_of_side_of_my_square-1,0), (len_of_side_of_my_square-1, len_of_side_of_my_square-1)]

    coordinates = get_coordinates(input_)
    coordinates = add_correct_tiles_to_edges(coordinates, edges_of_my_squares)
    grid = get_grid(coordinates, len_of_side_of_my_square)
    print()
    grid = get_deducted_tiles(coordinates, len_of_side_of_my_square, grid)
    print_grid(grid)
    # microsecs_to_print = build_microsecs_to_print()
    print()
    coordinates = get_coordinates(grid, exclude_char=["#", "."])
    # pprint(coordinates)
    # print()
    # printing_time = get_printing_time(coordinates, microsecs_to_print)
    # return (printing_time)

print(part1("example2"))


answer = """
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ
"""
answer = answer.split("\n")

answ2 = """
F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J
"""
answ2 = answ2.split("\n")

for line in answ2:
    for char in line:
        print(char, end=" ")
    print()



"""
F-7#F7
L.....
F..JF.
L..7..
F.....
L-J#LJ


F7F-.....7
|||F..|L..
..||FJL-..
...LJF-..J
L..7#L..-7
F..JF-.F7|
|F7#L..|||
|||F...JLJ
||||..---7
LJLJL----J

"""
