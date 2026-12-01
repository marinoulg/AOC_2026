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

print(part_1("example"))
print(part_2("example"))
print()
print(part_1())
print(part_2())
