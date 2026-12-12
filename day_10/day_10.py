from pprint import pprint
import pandas as pd

input_="example"
input_ = open(f"day_10/{input_}.txt", "r").read().split()
# print(input_)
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
    return grid

coordinates = get_coordinates(input_)
grid = get_grid(coordinates=coordinates, input_=input_)
print_grid(grid)

def go_up(set_of_coords,grid):
    up = 0
    x,y = set_of_coords
    while grid[x-1][y] != "#":
        x -= 1
        up +=1
    # print("after up:", (x,y))
    return up, (x,y)

def go_right(set_of_coords, grid):
    right = 0
    x,y = set_of_coords
    while grid[x][y+1] != "#":
        y += 1
        right +=1
    # print("after right:", (x,y))
    return right, (x,y)

def go_down(set_of_coords, grid):
    down = 0
    x,y = set_of_coords
    while grid[x+1][y] != "#":
        x += 1
        down +=1
    # print("after down:", (x,y))
    return down, (x,y)

def go_left(set_of_coords, grid):
    left = 0
    x,y = set_of_coords
    while grid[x][y-1] != "#":
        y -= 1
        left +=1
    # print("after left:", (x,y))
    return left, (x,y)

def one_round(set_of_coords):
    up, set_up = go_up(set_of_coords,grid)
    right, set_right = go_right(set_of_coords,grid)
    down, set_down = go_down(set_of_coords,grid)
    left, set_left = go_left(set_of_coords,grid)
    return up, right, down, left, set_up, set_right, set_down, set_left

def recurrence(coords_set,d_ = 0, string=str(), possible_path="", count=0):
    x,y = coords_set
    # breakpoint()
    while (x,y) not in coordinates["S"]:
        up, right, down, left, set_up, set_right, set_down, set_left = one_round((x,y))
        if d_%2==0:
            if down != 0:
                string += down*"D"
                if set_down in coordinates["S"]:
                    if possible_path != string:
                        return string
                else:
                    d_+= 1
                    if recurrence(set_down, d_, string, count=count-1) != recurrence(set_down, d_, string, count=count):
                        return recurrence(set_down,d_, string)
                    else: string
            elif up != 0:
                string += "U"*up
                if set_up in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    if recurrence(set_up, d_, string, count=count-1) != recurrence(set_down, d_, string, count=count):
                        recurrence(set_up,d_, string)
                    else: string

        if d_%2==1:
            if left != 0:
                string += "L"*left
                if set_left in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    if recurrence(set_left, d_, string, count=count-1) != recurrence(set_down, d_, string, count=count):
                        return recurrence(set_left,d_, string)
                    else: string
            elif right != 0:
                string += "R"*right
                if set_right in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    if recurrence(set_right, d_, string, count=count-1) != recurrence(set_down, d_, string, count=count):
                        return recurrence(set_right,d_, string)
                    else: return string

        count+=1
        print(string, count)



i = 1
set_of_coords = coordinates["@"][i]
print("start:", coordinates["@"][i])
up, right, down, left, set_up, set_right, set_down, set_left = one_round(coordinates["@"][i])

values = {}
for elem in ([up,down,left,right]):
    if elem not in values: values[elem] = 1
    else: values[elem] += 1

if values[0] == 3:
    print(recurrence(set_of_coords, d_=0))
    # print(recurrence(set_of_coords, d_=1))
else:
    print(up, right, down, left)
    if up > 0:
        print("up")
        print(recurrence(set_of_coords, d_=0))
    if down > 0:
        print("down")
        print(recurrence(set_of_coords, d_=0))
    if left > 0:
        print("left")
        print(recurrence(set_of_coords, d_=1))
    if right > 0:
        print("right")
        print(recurrence(set_of_coords, d_=1))


# print(recurrence(set_of_coords, d_=1))
