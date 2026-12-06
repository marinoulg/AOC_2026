# input_="puzzle_input"
input_ = "example"
input_ = open(f"day_6/{input_}.txt", "r").read().split()
# print(input_)

def create_dict(input_, reverse=False):
    all_links = []
    for elem in input_:
        if "," in elem:
            a, b = (elem.split("-"))
            for el in b.split(','):
                all_links.append("".join([a,"-",el]))
        else:
            all_links.append(elem)

    all_links_both_ways = []
    for elem in (all_links):
        a,b = elem.split("-")
        a, b = int(a), int(b)
        all_links_both_ways.append((a,b))

    mydict = {}
    for elem in all_links_both_ways:
        a,b = elem
        if a not in mydict: mydict[a] = [b]
        else: mydict[a].append(b)

        if reverse:
            if b not in mydict: mydict[b] = [a]
            else: mydict[b].append(a)

    return mydict

def count_occurrences_per_key_in_mydict(mydict):
    counts_mydict = {}
    for elem in mydict:
        counts_mydict[elem] = len(mydict[elem])
    return counts_mydict

class Node():
    def __init__(self, elem, mydict):
        self.leaves = mydict[elem]

mydict = create_dict(input_)
print()
counts_mydict = count_occurrences_per_key_in_mydict(mydict)
print(sorted(counts_mydict.items()))
print()

def recurrence(node):
    if node.leaves:
        poped = (node.leaves.pop(0))
        print(node.leaves)
        try: recurrence(n)
        except KeyError: print(f"For node {poped}, we are done.")

for num in mydict:
    print(num, end=": ")
    node = Node(num, mydict)
    while node.leaves != []:
        poped = (node.leaves.pop(0))
        print(node.leaves)
        try:
            n = Node(poped, mydict)
            print(poped, n.leaves)
            recurrence(node)
        except KeyError:
            print(f"For node {poped}, we are done.")
print()
print(Node(1, mydict).leaves)
print()









def example_solution(reverse=True):
    mydict = create_dict(input_, reverse)
    # print()
    counts_mydict = count_occurrences_per_key_in_mydict(mydict)
    # print(sorted(counts_mydict.items()))
    # print()
    max = 0
    center_int = []
    for k,v in counts_mydict.items():
        if v > max:
            max = v
            if center_int == []:
                center_int.append(k)
            else:
                center_int.pop(0)
                center_int.append(k)
        elif v == max:
            center_int.append(k)

    print(max, (center_int))

example_solution()
