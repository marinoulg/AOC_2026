from pprint import pprint
import pandas as pd

def get_coordinates(input_):
    coordinates = {}
    for x, line in enumerate(input_):
        for y, char in enumerate(line):
            if char == "@":
                if "@" in coordinates: coordinates["@"].append((x,y))
                else: coordinates["@"] = [(x,y)]
            elif char == ".":
                if "." in coordinates: coordinates["."].append((x,y))
                else: coordinates["."] = [(x,y)]
            elif char == "#":
                if "#" in coordinates: coordinates["#"].append((x,y))
                else: coordinates["#"] = [(x,y)]
            else:
                if "S" in coordinates: coordinates["S"].append((x,y))
                else: coordinates["S"] = [(x,y)]
    return coordinates

def print_grid(grid):
    for elem in grid:
        print("".join(elem))

def build_edges_of_grid(len_longueur, len_largeur):
    grid = []
    for _ in range(len_largeur):
        grid.append(["."]*len_longueur)
    return grid

def get_grid(input_, coordinates):
    # coordinates = get_coordinates(input_)
    len_longueur = len(input_[0])
    len_largeur = len(input_)
    grid = build_edges_of_grid(len_longueur, len_largeur)
    for k in coordinates:
        for v in coordinates[k]:
            x,y = v
            grid[x][y] = k
    return grid, len_longueur, len_largeur

def go_up(set_of_coords,grid):
    up = 0
    x,y = set_of_coords
    if (x-1) > -1:
        while grid[x-1][y] != "#":
            x -= 1
            up +=1
    # print("after up:", (x,y))
    return up, (x,y)

def go_right(set_of_coords, grid, len_longueur):
    right = 0
    x,y = set_of_coords
    if y+1 <= len_longueur:
        while grid[x][y+1] != "#":
            y += 1
            right +=1
    # print("after right:", (x,y))
    return right, (x,y)

def go_down(set_of_coords, grid, len_largeur):
    down = 0
    x,y = set_of_coords
    if (x+1) <= len_largeur-1:
        while grid[x+1][y] != "#":
            x += 1
            down +=1
    # print("after down:", (x,y))
    return down, (x,y)

def go_left(set_of_coords, grid):
    left = 0
    x,y = set_of_coords
    if y-1 > -1:
        while grid[x][y-1] != "#":
            y -= 1
            left +=1
    # print("after left:", (x,y))
    return left, (x,y)

def one_round(set_of_coords, len_largeur, len_longueur):
    up, set_up = go_up(set_of_coords,grid)
    right, set_right = go_right(set_of_coords,grid, len_longueur)
    down, set_down = go_down(set_of_coords,grid, len_largeur)
    left, set_left = go_left(set_of_coords,grid)
    return up, right, down, left, set_up, set_right, set_down, set_left

def recurrence(coords_set,d_, string, len_largeur, len_longueur):
    x,y = coords_set

    while coords_set not in coordinates["S"]:
        up, right, down, left, set_up, set_right, set_down, set_left = one_round((x,y), len_largeur, len_longueur)
        if d_%2==0:
            if down != 0:
                string += down*"D"
                if set_down in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    return recurrence(set_down,d_, string, len_largeur=len_largeur, len_longueur=len_longueur)
            if up != 0:
                string += up*"U"
                if set_up in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    return recurrence(set_up,d_, string, len_largeur=len_largeur, len_longueur=len_longueur)

        if d_%2==1:
            if left != 0:
                string += left*"L"
                if set_left in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    return recurrence(set_left,d_, string, len_largeur=len_largeur, len_longueur=len_longueur)
            if right != 0:
                string += right*"R"
                if set_right in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    return recurrence(set_right,d_, string, len_largeur=len_largeur, len_longueur=len_longueur)

        print(string)
    return None


input_="puzzle_input"
input_ = open(f"day_10/{input_}.txt", "r").read().split("\n")

splits = []
for i,elem in enumerate(input_):
    if elem == "": splits.append(i)

# print(splits)
ex1 = (input_[:splits[0]])
ex2 = (input_[splits[0]+1:splits[1]])
ex3 = (input_[splits[1]+1:])
# ex4 = (input_[splits[2]+1:])

coordinates = get_coordinates(ex2)
grid, len_longueur, len_largeur = get_grid(coordinates=coordinates, input_=ex2)
print_grid(grid)
print()

i = 2
set_of_coords = coordinates["@"][i]
print("start:", coordinates["@"][i])
up, right, down, left, set_up, set_right, set_down, set_left = one_round(coordinates["@"][i], len_longueur=len_longueur, len_largeur=len_largeur)
print([up, right, down, left], set_up, set_right, set_down, set_left)

values = {}
for elem in ([up,down,left,right]):
    if elem not in values: values[elem] = 1
    else: values[elem] += 1

if values[0] == 3:
    """
    if only 1 way is possible
    """
    if (up > 0 or down > 0): print(recurrence(set_of_coords, d_=0, string=str(), len_largeur=len_largeur, len_longueur=len_longueur))
    else: print(recurrence(set_of_coords, d_=1, string=str(), len_largeur=len_largeur, len_longueur=len_longueur))
else:
    "if possible ways are possible, even if they do not lead to S"
    if up > 0: print(recurrence(set_of_coords, d_=0, string=str(), len_largeur=len_largeur, len_longueur=len_longueur))
    if down > 0: print(recurrence(set_of_coords, d_=0, string=str(), len_largeur=len_largeur, len_longueur=len_longueur))
    # if left > 0: print(recurrence(set_of_coords, d_=1, string=str(), len_largeur=len_largeur, len_longueur=len_longueur))
    # if right > 0: print(recurrence(set_of_coords, d_=1, string=str(), len_largeur=len_largeur, len_longueur=len_longueur))

# first = ["DDDDRRRR",
#          "RRRRDDDD",
#          "DDDDRRUURRDD"]
second = [

]
