from collections import defaultdict

def interm(input_="puzzle_input",
           k = 3):
    input_ = open(f"day_1/{input_}.txt", "r").read().split()
    input_ = [int(elem) for elem in input_]

    res = defaultdict(list)
    count = 0
    si = sorted(input_)
    first = si[0]
    for elem in si[1:]:
        if elem == first:
            count+=1

        elif elem != first:
            res[count].append(first)

            count = 1
            first = elem

    count = 0
    for elem in si[::-1]:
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

# print(part_1("example"))
# print(part_2("example"))
# print()
# print(part_1())
# print(part_2())

# -------------------------------- Another possibility --------------------------------
# cf solution video for https://neetcode.io/problems/top-k-elements-in-list/solution in my way

def initialize(input_="puzzle_input", k=3):
    input_ = open(f"day_1/{input_}.txt", "r").read().split()
    count = {}
    freq = [[] for i in range(len(input_))]
    # print(freq)

    for n in input_:
        if n not in count: count[n] = 1
        else: count[n] += 1

    return freq

def part_1(input_="puzzle_input", k=3):
    freq = initialize(input_, k)
    res = []
    for elem in freq[::-1]:
        if elem != []:
            res.append(elem)
        if len(res) == 3:
            break

    res = ("".join(str([str(elem) for elem in res])).replace("[","").replace("]","").replace("'","").replace('"',"").replace(",","").split()[:3])
    res = [int(elem) for elem in res]

    result = 1
    for elem in res:
        result*=elem
    return(result)

def part_2(input_="puzzle_input", k=3):
    freq = initialize(input_, k)
    res = []
    for elem in freq:
        if elem != []:
            res.append(elem)
        if len(res) == 3:
            break

    res = ("".join(str([str(elem) for elem in res])).replace("[","").replace("]","").replace("'","").replace('"',"").replace(",","").split()[:3])
    res = [int(elem) for elem in res]

    result = 1
    for elem in res:
        result*=elem
    return(result)

# print(part_1("example"))
# print(part_2("example"))
# print(part_1())
# print(part_2())

# -------------------------------- Another possibility --------------------------------
# from my solution submitted at https://neetcode.io/problems/top-k-elements-in-list/solution

def topKFrequent(input_="puzzle_input",
                 k=3,
                 part_1=False, part_2=False) -> list[int]:
    # k = le nombre de chiffres attendus dans l'array finale
    input_ = open(f"day_1/{input_}.txt", "r").read().split()
    nums = [int(elem) for elem in input_]

    mydict = {}
    for num in nums:
        if num not in mydict: mydict[num] = 1
        else: mydict[num] += 1

    values = list(mydict.values())

    if part_1: reverse = True
    else: reverse = False
    values_to_keep = (sorted(values, reverse=reverse)[:k])

    result = [key if value in values_to_keep else 1 for key, value in mydict.items()]
    # print(result)

    res = 1
    for elem in result:
        res*=elem

    return res

print(topKFrequent(part_1=True))
print(topKFrequent(part_2=True))
