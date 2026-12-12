from pprint import pprint
from math import prod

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
    len_longueur = len((input_[0]).replace(" ",""))
    len_largeur = len(input_)
    grid = build_edges_of_grid(len_longueur, len_largeur)
    for k in coordinates:
        for v in coordinates[k]:
            x,y = v
            grid[x][y] = k
    return grid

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

def one_round(set_of_coords, grid):
    up, set_up = go_up(set_of_coords,grid)
    right, set_right = go_right(set_of_coords,grid)
    down, set_down = go_down(set_of_coords,grid)
    left, set_left = go_left(set_of_coords,grid)
    return up, right, down, left, set_up, set_right, set_down, set_left

def recurrence(coords_set,d_, string, coordinates, grid):
    x,y = coords_set

    while coords_set not in coordinates["S"]:
        up, right, down, left, set_up, set_right, set_down, set_left = one_round((x,y), grid)
        if d_%2==0:
            if down != 0:
                string += down*"D"
                grid[x][y] = "#"
                if set_down in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    return recurrence(set_down,d_, string,coordinates, grid)
            if up != 0:
                string += up*"U"
                grid[x][y] = "#"
                if set_up in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    return recurrence(set_up,d_, string,coordinates, grid)

        if d_%2==1:
            if left != 0:
                string += left*"L"
                grid[x][y] = "#"
                if set_left in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    return recurrence(set_left,d_, string,coordinates, grid)
            if right != 0:
                string += right*"R"
                grid[x][y] = "#"
                if set_right in coordinates["S"]:
                    return string
                else:
                    d_+= 1
                    return recurrence(set_right,d_, string,coordinates, grid)

        print(string)
    return None

def length_interm_liste(myliste):
    length = 0
    for elem in myliste:
        length += len(elem)
    return length

def length_interm_liste(myliste):
    length = 0
    for elem in myliste:
        length += len(elem)
    return length

def get_interm_list(ex):


    res = []
    for i in range(len(coordinates["@"])):
        set_of_coords = coordinates["@"][i]
        up, right, down, left, set_up, set_right, set_down, set_left = one_round(coordinates["@"][i], grid)
        values = {}
        for elem in ([up,down,left,right]):
            if elem not in values: values[elem] = 1
            else: values[elem] += 1

        if values[0] == 3:
            """
            if only 1 way is possible
            """
            if (up > 0 or down > 0): res.append(recurrence(set_of_coords, coordinates=coordinates, grid=grid, d_=0, string=str()))
            else: res.append(recurrence(set_of_coords, coordinates=coordinates, grid=grid, d_=1, string=str()))
    return (res)


input_name="puzzle_input_bis"


ex1 = """
# #	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#
# #	@	.	.	.	.	#	.	#	@	#	.	.	.	.	.	#	@	.	.	.	.	.	.	#	@	#	.	.	.	#	.	#
# #	#	#	#	#	.	#	.	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#
# #	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	#
# #	.	#	.	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#
# #	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	#	.	#	.	#	.	.	.	#
# #	.	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	.	#	#	#	.	#
# #	.	.	.	#	.	.	S	#	.	#	.	.	.	.	S	#	.	.	.	.	.	#	S	#	.	.	.	.	.	#	S	#
# #	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#
# """

# ex2 = """
# #	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#
# #	@	#	.	#	.	#	@	.	.	.	.	#	@	.	.	#	.	#	@	#	.	#	.	#	@	.	.	#	.	#	@	#	.	#	.	#	@	#	.	.	.	#	@	.	.	.	.	#	@	.	.	.	.	#	@	#	.	.	.	#	@	#	.	.	.	#	@	#	.	.	.	#
# #	.	#	.	#	.	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	#	#	.	#	#	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#	.	#
# #	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	#
# #	.	#	#	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#
# #	.	.	.	.	S	#	.	#	.	#	S	#	.	.	.	.	S	#	.	.	.	.	S	#	.	.	.	#	S	#	.	.	.	#	S	#	.	.	.	.	S	#	.	.	.	#	S	#	.	.	.	.	S	#	.	.	.	.	S	#	.	.	.	.	S	#	.	#	.	#	S	#
# #	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#
# """

# ex3 = """
# #	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#
# #	@	.	.	.	.	.	.	#	@	#	.	.	.	#	.	#	@	.	.	.	.	.	.	#	@	.	.	.	.	.	.	#	@	.	.	.	.	.	.	#
# #	#	#	#	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#
# #	.	.	.	#	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	#	.	.	.	#
# #	.	#	#	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#
# #	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	.	.	#	.	#	.	#	.	.	.	#
# #	.	#	.	#	#	#	.	#	.	#	#	#	.	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	.	#
# #	.	#	.	.	.	#	S	#	.	.	.	#	.	.	S	#	.	#	.	.	.	.	S	#	.	.	.	#	.	#	S	#	.	.	.	#	.	#	S	#
# #	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#
# """

# ex4 = """
# #	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#
# #	@	.	.	.	.	.	.	#	.	.	.	#	.	#	.	#	@	.	.	#	.	#	.	#	.	.	.	.	.	.	.	#	@	.	.	.	.	.	.	#	.	.	.	.	.	#	.	#
# #	#	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#
# #	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	#	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	#
# #	#	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	.	#
# #	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	#	.	#	.	.	.	.	.	.	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	.	.	#
# #	.	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#
# #	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	.	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	.	.	.	.	.	.	#
# #	.	#	#	#	.	#	.	#	.	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#
# #	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	.	.	.	.	#
# #	.	#	.	#	#	#	.	#	#	#	#	#	.	#	.	#	.	#	#	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#
# #	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	.	.	.	.	#
# #	.	#	#	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#
# #	.	.	.	#	.	#	.	#	.	#	.	.	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	.	.	.	.	.	.	#
# #	#	#	.	#	.	#	#	#	#	#	.	#	#	#	.	#	.	#	#	#	.	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#
# #	.	.	.	#	.	.	.	.	.	.	.	#	.	#	S	#	.	.	.	.	.	#	.	#	.	.	.	.	.	.	S	#	.	.	.	.	.	.	.	.	.	#	.	.	.	#	S	#
# #	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#
# """

# ex5 = """
# #	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#
# #	@	.	.	.	.	.	.	#	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	#	@	#	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	#	.	.	.	#
# #	#	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	.	#	.	#	.	#	#	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#
# #	.	#	.	.	.	.	.	#	.	#	.	.	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	#	.	#	.	.	.	#
# #	#	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	#	#
# #	.	.	.	#	.	#	.	#	.	#	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	.	.	#	.	.	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	#	.	.	.	.	.	.	.	#	.	#	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	#
# #	.	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#	.	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#
# #	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	.	.	.	.	.	.	.	.	#	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	.	.	#	.	.	.	.	.	#
# #	#	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#
# #	.	#	.	.	.	.	.	#	.	.	.	#	.	#	.	.	.	.	.	.	.	.	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	.	.	#	.	#	.	#	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#
# #	.	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	#	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	.	#
# #	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	#
# #	#	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#
# #	.	.	.	#	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	.	.	.	.	.	.	#	.	#	.	#	.	.	.	.	.	#	.	.	.	#
# #	.	#	#	#	#	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	.	#	.	#	#	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	.	#
# #	.	#	.	.	.	#	.	#	.	.	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	#
# #	.	#	.	#	.	#	.	#	#	#	.	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#	#	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	#	#
# #	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	#	.	#	.	#
# #	#	#	.	#	.	#	#	#	.	#	#	#	.	#	.	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	#	#
# #	.	.	.	#	.	#	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	#
# #	.	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	.	#	#	#	.	#
# #	.	#	.	.	.	#	.	#	.	.	.	.	.	.	.	.	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	.	.	#
# #	.	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#
# #	.	#	.	.	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	#
# #	.	#	#	#	#	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	.	#	.	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#
# #	.	.	.	#	.	.	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	.	.	.	.	.	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	#	.	#	.	#	.	#	.	.	.	#	.	.	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#
# #	#	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	.	#	#	#	.	#	#	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	.	#
# #	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	#	.	.	.	.	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	#	.	#	.	#	.	#	.	.	.	#	.	#	.	#
# #	.	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	.	#	#	#	.	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#	.	#	.	#	.	#	.	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#
# #	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	.	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	#
# #	#	#	.	#	.	#	#	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#
# #	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	.	.	#
# #	.	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#
# #	.	.	.	.	.	#	.	#	.	#	.	#	.	.	.	.	.	#	.	#	.	#	.	#	.	#	.	.	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	#	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	.	.	.	.	#	.	#	.	#	.	.	.	.	.	#
# #	#	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#	#	#	.	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#
# #	.	.	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	.	.	.	.	.	.	#	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	.	.	#
# #	#	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	.	#	#	#	.	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#
# #	.	.	.	#	.	.	.	.	.	#	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	.	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#
# #	.	#	#	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	#	#	.	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#
# #	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	#	.	#
# #	.	#	.	#	.	#	.	#	#	#	.	#	.	#	#	#	.	#	#	#	.	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	.	#	.	#	.	#	.	#	.	#	.	#	#	#	.	#	#	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	.	#	.	#	.	#	.	#	.	#	.	#	#	#	.	#	#	#	.	#	.	#
# #	.	#	.	#	.	#	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	#	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	#	.	#	.	#	.	#	.	.	.	#	.	#	.	#	.	#	.	.	.	#	.	#
# #	.	#	.	#	.	#	#	#	.	#	#	#	#	#	.	#	#	#	.	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	.	#	.	#	#	#	.	#
# #	.	#	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	#	.	.	.	.	.	.	.	#	.	#	.	.	.	#	.	#
# #	.	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	.	#	#	#	.	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	.	#	#	#	.	#	.	#	.	#	.	#	#	#	#	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#
# #	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	#	.	.	.	#	.	#	.	.	.	#	.	.	.	#	.	.	.	.	.	#	.	#	.	#	.	.	.	#	.	#	.	.	.	.	.	#	.	.	.	.	.	.	.	#	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	#	.	#	.	#	.	#
# #	.	#	#	#	#	#	.	#	.	#	#	#	#	#	#	#	.	#	.	#	#	#	#	#	.	#	.	#	#	#	.	#	.	#	#	#	#	#	#	#	#	#	#	#	.	#	.	#	#	#	.	#	#	#	#	#	#	#	#	#	.	#	#	#	#	#	.	#	#	#	#	#	.	#	.	#	.	#	#	#	#	#	#	#	.	#	#	#	.	#	.	#	.	#	#	#
# #	.	.	.	.	.	.	.	#	.	.	.	.	.	.	.	.	.	#	.	.	.	.	.	.	.	#	.	.	.	.	.	#	.	.	.	.	.	.	.	.	.	.	.	.	.	#	S	#	.	#	.	.	.	.	.	.	.	.	.	.	.	#	.	.	.	#	.	.	.	.	.	.	.	#	.	#	.	.	.	.	.	.	.	#	.	.	.	.	.	#	.	#	.	.	S	#
# #	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#	#
# .	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.	.
# """


ex = ex1.replace("	", "")
ex = ex.split("\n")[1:]
coordinates = get_coordinates(ex)
grid = get_grid(coordinates=coordinates, input_=ex)
print(get_interm_list(ex1))
res = []
for i in range(len(coordinates["@"])):
    set_of_coords = coordinates["@"][i]
    up, right, down, left, set_up, set_right, set_down, set_left = one_round(coordinates["@"][i], grid)
    values = {}
    for elem in ([up,down,left,right]):
        if elem not in values: values[elem] = 1
        else: values[elem] += 1

    if values[0] == 3:
        """
        if only 1 way is possible
        """
        if (up > 0 or down > 0): res.append(recurrence(set_of_coords, coordinates=coordinates, grid=grid, d_=0, string=str()))
        else: res.append(recurrence(set_of_coords, coordinates=coordinates, grid=grid, d_=1, string=str()))


def res_part1(input_name):
    input_ = open(f"day_10/{input_name}.txt", "r").read().split("\n")
    splits = []
    # print(input_)

    for i,elem in enumerate(input_):
        if elem == "":
            splits.append(i)

    # print(splits)
    results = []
    breakpoint()
    for i in range(len(splits)):
        if i != 0:
            string_tmp = input_[splits[i-1]:splits[i]][0]
            results.append(get_interm_list(string_tmp))
        else:
            string_tmp = input_[:splits[i]][0]
            results.append(get_interm_list(string_tmp))
    # ex2 = (input_[splits[0]+1:splits[1]])[0]
    # ex3 = (input_[splits[1]+1:])[0]
    # ex4 = (input_[splits[2]+1:])[0]
    # ex5 = (input_[splits[3]+1:])[0]
    # print(type(ex1), type(ex2), type(ex3), type(ex4), type(ex5))

    # first = get_interm_list(ex1)
    # second = get_interm_list(ex2)
    # third = get_interm_list(ex3)
    # fourth = get_interm_list(ex4)
    # fifth = get_interm_list(ex5)
    return prod(results)
    # return (length_interm_liste(first))*(length_interm_liste(second))*(length_interm_liste(third))*(length_interm_liste(fourth))*(length_interm_liste(fifth))

# print(res_part1(input_name))
