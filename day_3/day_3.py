from datetime import datetime
from tqdm import tqdm

# input_="puzzle_input"
input_="examplep24"
input_ = open(f"day_3/{input_}.txt", "r").read().split()

def create_coordinates(input_, c):
    coordinates = []
    for i, elem in enumerate(input_):
        for j, char in enumerate(elem):
            if char==c:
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
            else: next
    poss = []
    for elem in possibles:
        if elem not in poss:
            poss.append(elem)
    return poss

def res_p2(input_):
    coordinates = create_coordinates(input_)
    pairs = get_pairs(coordinates)
    squares = []
    possibles = []
    for elem in tqdm(coordinates[::-1]):
        possibles = all_possible_squares_for_1_coord_rotated(coordinates, elem, possibles, pairs)

    for elem in possibles:
        elem = list(set(elem))
        if len(elem) == 4: squares.append(elem)
    print(len(squares))
    return res(input_) + (len(squares))

# before = datetime.now()
# print(res_p2(input_))
# after = datetime.now()
# print(after-before)

# 391 too low
coordinates_hash = create_coordinates(input_, "#")
coordinates_points = create_coordinates(input_, ".")
pairs = get_pairs(coordinates_hash)
# for pair in pairs:
#     print(pair)
# print(len(pairs))
print(coordinates_hash)
print()
# print(coordinates_points)
# print()
all_coords = []
for i, elem in enumerate(input_):
    for j, char in enumerate(elem):
        all_coords.append((i,j))

# print((all_coords))
if len(input_)%2 == 1:
    middle = int(len(input_)/2)

print((middle, middle))

# original
for i, elem in enumerate(all_coords):
    x,y = elem
    if elem in coordinates_hash:
        print("#", end="")
        i += 1
    else:
        print('.', end="")
        i += 1
    if i % (len(input_))==0 and i != 0: print()
print()

# starting clock-wise rotation
def one_rotation_anticlockwise(coordinates_hash, middle):
    new_coords = []
    for elem in coordinates_hash:
        x,y = elem
        if x <= middle and y < middle:
            y -= 1
        elif x >= middle and y > middle:
            y += 1
        elif x < middle and y > middle:
            x -= 1
        elif x > middle and y < middle:
            x += 1

        new_coords.append((x,y))
    return new_coords

def one_rotation_clockwise(coordinates_hash, middle):
    new_coords = []
    for elem in coordinates_hash:
        x,y = elem
        if x <= middle and y < middle:
            x += 1
        elif x >= middle and y > middle:
            x -= 1
        elif x < middle and y > middle:
            y -= 1
        elif x > middle and y < middle:
            y += 1

        new_coords.append((x,y))
    return new_coords

new_coords = one_rotation_anticlockwise(coordinates_hash, middle)
print(new_coords)
for i, elem in enumerate(all_coords):
    if elem in new_coords:
        print("#", end="")
        i += 1
    else:
        print('.', end="")
        i += 1
    if i % (len(input_))==0 and i != 0: print()
print()

new_coords = one_rotation_anticlockwise(new_coords, middle)
print(new_coords)
for i, elem in enumerate(all_coords):
    if elem in new_coords:
        print("#", end="")
        i += 1
    else:
        print('.', end="")
        i += 1
    if i % (len(input_))==0 and i != 0: print()
print()

new_coords = one_rotation_anticlockwise(new_coords, middle)
print(new_coords)
for i, elem in enumerate(all_coords):
    if elem in new_coords:
        print("#", end="")
        i += 1
    else:
        print('.', end="")
        i += 1
    if i % (len(input_))==0 and i != 0: print()
print()

new_coords = one_rotation_anticlockwise(new_coords, middle)
print(new_coords)
for i, elem in enumerate(all_coords):
    if elem in new_coords:
        print("#", end="")
        i += 1
    else:
        print('.', end="")
        i += 1
    if i % (len(input_))==0 and i != 0: print()
print()

# new_coords = one_rotation_clockwise(new_coords, middle)
# print(new_coords)
# for i, elem in enumerate(all_coords):
#     if elem in new_coords:
#         print("#", end="")
#         i += 1
#     else:
#         print('.', end="")
#         i += 1
#     if i % (len(input_))==0 and i != 0: print()
# print()

# new_coords = one_rotation_clockwise(new_coords, middle)
# print(new_coords)
# for i, elem in enumerate(all_coords):
#     if elem in new_coords:
#         print("#", end="")
#         i += 1
#     else:
#         print('.', end="")
#         i += 1
#     if i % (len(input_))==0 and i != 0: print()
# print()
# new_coords = one_rotation_clockwise(new_coords, middle)
# print(new_coords)
# for i, elem in enumerate(all_coords):
#     if elem in new_coords:
#         print("#", end="")
#         i += 1
#     else:
#         print('.', end="")
#         i += 1
#     if i % (len(input_))==0 and i != 0: print()
# print()
# new_coords = one_rotation_clockwise(new_coords, middle)
# print(new_coords)
# for i, elem in enumerate(all_coords):
#     if elem in new_coords:
#         print("#", end="")
#         i += 1
#     else:
#         print('.', end="")
#         i += 1
#     if i % (len(input_))==0 and i != 0: print()
# print()
