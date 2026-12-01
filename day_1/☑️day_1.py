from collections import defaultdict
import math

def interm(input_="puzzle_input",
           k = 3):
    input_ = open(f"day_1/{input_}.txt", "r").read().split()
    input_ = [int(elem) for elem in input_]

    res = defaultdict(list)
    count = 0
    first = sorted(input_)[0]
    for elem in sorted(input_)[1:]:
        if elem == first:
            count+=1

        elif elem != first:
            res[count].append(first)
            count = 1
            first = elem

    count = 0
    for elem in sorted(input_)[::-1]:
        if (first) == elem:
            count+=1
        else:
            res[count].append(first)
            break

    res = dict(res)
    return res

# -------------------------------- PART 1 --------------------------------
def part_1(input_="puzzle_input",
           k = 3):

    res = interm(input_, k)
    result = 1
    c = 0
    for elem in (sorted(list(res.items()), reverse=True)[:k]):
        k, v = elem
        if len(v) == 1:
            result*=v[0]
            c+=1
        elif len(v) == 2:
            result*=v[0]
            result*=v[1]
            c+=2

        if c == k-1:
            break

    return(result)

# -------------------------------- PART 2 --------------------------------
def part_2(input_="puzzle_input",
           k = 3):

    res = interm(input_, k)
    result = 1
    c = 0
    # print((sorted(list(res.items()))[:k]))

    results = []
    for elem in (sorted(list(res.items()))[:k]):
        k, v = elem
        if len(v) == 1:
            # print(v)
            result*=v[0]
            c+=1
            results.append((c, result))

        elif len(v) == 2:
            for elem in v[::-1]:
                result*=elem
                c+=1
                results.append((c, result))

    # print(results)

    return(results)[k-1][1]

print(part_1("example"))
print(part_2("example"))
print()
print(part_1())
print(part_2())

# -------------------------------- Another possibility --------------------------------
# cf solution video for https://neetcode.io/problems/top-k-elements-in-list/solution in my way

def initialize(input_="puzzle_input", k=3):
    input_ = (open(f"day_1/{input_}.txt", "r").read().split()); count = {}; freq = [[] for i in range(len(input_))]; [count.update({n: count.get(n, 0) + 1}) for n in input_]; [freq[c].append(n) for n, c in count.items()]
    return freq

def part_1(input_="puzzle_input", k=3):
    freq = initialize(input_, k); res = [int(elem) for elem in ("".join(str([str(elem) for elem in [elem for elem in freq[::-1] if elem != []][:]])).replace("[","").replace("]","").replace("'","").replace('"',"").replace(",","").split()[:k])]
    return math.prod(res, start=1)

def part_2(input_="puzzle_input", k=3):
    freq = initialize(input_, k); res = [int(elem) for elem in ("".join(str([str(elem) for elem in [elem for elem in freq if elem != []][:]])).replace("[","").replace("]","").replace("'","").replace('"',"").replace(",","").split()[:k])]
    return math.prod(res, start=1)


# print(part_1("example"))
# print(part_2("example"))
# print(part_1())
# print(part_2())

# -------------------------------- Another possibility --------------------------------
# from my solution submitted at https://neetcode.io/problems/top-k-elements-in-list/solution
# twicked to create a one_liner
def topKFrequent(input_="puzzle_input",
                 k=3,
                 part_1=False, part_2=False) -> list[int]:

    if part_1: reverse = True
    else: reverse = False
    return math.prod([key if value in (sorted(list({num: [int(elem) for elem in open(f"day_1/{input_}.txt", "r").read().split()].count(num) for num in set([int(elem) for elem in open(f"day_1/{input_}.txt", "r").read().split()])}.values()), reverse=reverse)[:k]) else 1 for key, value in {num: [int(elem) for elem in open(f"day_1/{input_}.txt", "r").read().split()].count(num) for num in set([int(elem) for elem in open(f"day_1/{input_}.txt", "r").read().split()])}.items()], start=1)

# print(topKFrequent(part_1=True))
# print(topKFrequent(part_2=True))
