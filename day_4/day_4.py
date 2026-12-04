input_="example"
input_ = open(f"day_4/{input_}.txt", "r").read().split()
print(input_)
print()

def return_sequence_without_extra_exclam(sequence):
    for i in range(len(sequence)-1, 0, -1):
        char = sequence[i]
        if char=="?":
            sequence = sequence[:i]
        else:
            return sequence

input_dict_count = []
input_all_length = []
input_all_sets = []
for elem in input_:
    input_all_sets.append(sorted(list(set(elem))))
    tmp = {}
    for char in elem:
        if char in tmp: tmp[char] += 1
        else: tmp[char] = 1
    input_dict_count.append(list(tmp.items()))
    input_all_length.append((len(elem)))

# print(input_dict_count)
# missing cases of "test"
# for elem in input_:
#     print(elem, end = " — ")
#     if elem[0] != "?":
#         letter = elem[0]
#         list_tmp = (elem.replace(letter," ").split())
#         if len(list_tmp) > 1 and len(set(list_tmp)) == 1:
#             sequence = ("r"+list_tmp[0])
#             print("sequence:", sequence)
#         else:
#             ""
#             print()

#     else:
#         elem_bis = elem.replace("?", "")
#         # print(elem, end=": ")
#         if len(elem_bis) > 1 :
#             if len(elem) - len(elem_bis) == 1:
#                 sequence = elem_bis
#                 print("sequence:", sequence)
#             else:
#                 letter = elem[0]
#                 print()
#             # print("letter:", letter)
#         elif len(elem_bis) == 1:
#             sequence = elem_bis[0]
#             print("sequence:", sequence)
#         else:
#             sequence = "r"
#             print("sequence:", sequence)

test = ['o??v???y', '??bg?v??']

test_input_dict_count = [
    [('o', 1), ('?', 5), ('v', 1), ('y', 1)],
    [('?', 5), ('b', 1), ('g', 1), ('v', 1)]
    ]

testdict = []
for elem in test:
    tmp = {}
    for char in elem:
        if char in tmp: tmp[char] += 1
        else: tmp[char] = 1
    testdict.append(tmp)

print(testdict)
print()

for _, elem in enumerate(test):
    # print(elem, end = " — ")
    if elem[0] != "?":
        letter = elem[0]
        list_tmp = (elem.replace(letter," ").split())
        if len(list_tmp) > 1 and len(set(list_tmp)) == 1:
            sequence = ("r"+list_tmp[0])
            # print("sequence:", sequence)
        # else:
        #     print()

    else:
            ""
            c = 0
            for i, char in enumerate(elem):
                if char == "?":
                    elem = elem.replace(char, "", 1)
                    c+=1
                    testdict[_][char] -= 1
                    if testdict[_][char] == 0: del testdict[_][char]

                else:
                    next
                    if c > 0:
                        c+=1
                        testdict[_][char] -= 1
                        if testdict[_][char] == 0: del testdict[_][char]
                    ""
                print(elem, char, testdict[_])

                if testdict[_]["?"] >= 0 and len(testdict[_])==2:
                    sequence = elem
                    break
            sequence = return_sequence_without_extra_exclam(sequence)
            print("sequence:", sequence)





# sequence = return_sequence_without_extra_exclam(sequence)
# print(sequence)

    # else:
    #     ""
    #     c = 0
    #     for i, char in enumerate(elem):
    #         print(char)
    #         if char == "?":
    #             elem = elem.replace(char, "", 1)
    #             c+=1
    #             testdict[_][char] -= 1
    #         else:
    #             next
    #             if c > 0:
    #                 c+=1
    #                 testdict[_][char] -= 1
    #             # c += 1
    #             ""
    #         # print(elem, c, testdict[_])
    #         if testdict[_]["?"] - c == 0:
    #             # print(char)
    #             sequence = elem
    #             break
    #     print("sequence:", sequence)

    #     print()
