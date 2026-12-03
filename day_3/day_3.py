from datetime import datetime
from tqdm import tqdm

# input_="puzzle_input"
input_="examplep26"
input_ = open(f"day_3/{input_}.txt", "r").read().split()
# print(len(input_))

def create_coordinates(input_):
    coordinates = []
    for i, elem in enumerate(input_):
        for j, char in enumerate(elem):
            if char=="#":
                coordinates.append((i,j))
    return coordinates

def all_possible_squares_for_1_coord(coordinates, start, possibles):
    x_start, y_start = start
    for i, _ in enumerate(coordinates):
        i +=1
        tmp = []
        if (x_start, y_start-i) in coordinates:
            tmp.append((x_start, y_start-i))
            tmp.append((x_start, y_start))
            if (x_start-i, y_start) in coordinates: tmp.append((x_start-i, y_start))
            if (x_start-i, y_start-i) in coordinates: tmp.append((x_start-i, y_start-i))
            if len(list(set(tmp))) == 4: possibles.append(list(set(tmp)))
    return possibles

def res(input_):
    coordinates = create_coordinates(input_)
    squares = []
    possibles = []
    for elem in coordinates[::-1]:
        possibles = all_possible_squares_for_1_coord(coordinates, elem, possibles)
    for elem in possibles:
        if len(list(set(elem))) == 4: squares.append((list(set(elem))))
    return (len(squares))

# print(res(input_))

# ------------------------ PART 2 ------------------------
def get_pairs(coordinates):
    pairs = []
    for i in range(len(coordinates)):
        for j in range(len(coordinates)):
            pairs.append((i,j))
            pairs.append((j,i))
        if i == (len(coordinates)):
            break

    # print("pairs done")
    return pairs

def all_possible_squares_for_1_coord_rotated(coordinates, start, possibles, pairs):
    x_start, y_start = start

    for i, j in pairs:
        tmp = []
        if (x_start-j, y_start-i) in coordinates and (x_start-i, y_start+j) in coordinates and (x_start-i-j, y_start+j-i) in coordinates:
            tmp.append((x_start-j, y_start-i))
            tmp.append((x_start, y_start))
            tmp.append((x_start-i, y_start+j))
            tmp.append((x_start-i-j, y_start-i+j))
            tmp = list(set(tmp))
            if len(tmp)== 4: possibles.append(sorted(tmp))
    poss = []
    for elem in possibles:
        if elem not in poss:
            poss.append(elem)
    # print(len(poss))
    # poss = []
    # for elem in poss:
    #     if elem not in poss:
    #         poss.append(elem)
    # print(len(poss))
    return poss

def res_p2(input_):
    coordinates = create_coordinates(input_)
    pairs = get_pairs(coordinates)
    # print(len(coordinates))
    squares = []
    possibles = []
    for elem in tqdm(coordinates[::-1]):
        # possibles = all_possible_squares_for_1_coord(coordinates, elem, possibles)
        possibles = all_possible_squares_for_1_coord_rotated(coordinates, elem, possibles, pairs)

    for elem in possibles:
        if len(list(set(elem))) == 4: squares.append((list(set(elem))))
    return (len(squares))

before = datetime.now()
print(res_p2(input_))
after = datetime.now()
print(after-before)

# 391 too low
