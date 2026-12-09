input_="puzzle_input"
# input_ = 'example'
input_ = open(f"day_4/{input_}.txt", "r").read().split()
# print(input_)
print()

def return_sequence_without_extra_exclam(sequence):
    for i in range(len(sequence)-1, 0, -1):
        char = sequence[i]
        if char=="?":
            sequence = sequence[:i]
        else:
            return sequence

def create_testdict(input_):
    testdict = []
    for elem in input_:
        tmp = {}
        for char in elem:
            if char in tmp: tmp[char] += 1
            else: tmp[char] = 1
        testdict.append(tmp)
    return testdict

def condition0(sequences, to_pop, _, elem):
    sequence = elem.replace("?", "")
    sequences.append((elem, sequence))
    to_pop.append(_)
    _ += 1
    return sequences, to_pop, _

def condition1(sequences, to_pop, _, elem):
    sequence = elem[0]+elem[-1]+elem[-1]
    sequences.append((elem, sequence))
    to_pop.append(_)
    return sequences, to_pop

def condition2(sequences, to_pop, _, elem):
    sequence = elem.replace("?", elem[-1])
    sequences.append((elem, sequence))
    to_pop.append(_)
    return sequences, to_pop

def condition3(sequences, to_pop, _, elem, elem_og):
    sequence = elem[-1] + elem[0]+elem[0]
    sequences.append((elem_og, sequence))
    to_pop.append(_)
    return sequences, to_pop

def condition4(sequences, to_pop, _, elem, elem_og):
    sequence = elem[-1]+elem[-1]+elem[2]
    sequences.append((elem_og, sequence))
    to_pop.append(_)
    return sequences, to_pop

def condition5(sequences, to_pop, _, elem):
    sequence = (list(set(elem.replace("?",""))))[0]
    sequences.append((elem, sequence))
    to_pop.append(_)
    return sequences, to_pop

def condition6(sequences, to_pop, _, elem, count):
    for idx in range(len(elem)-1):
        if elem[idx]=="?": count+=1
        if elem[idx+1] != "?" and elem[idx] != "?":
            if count%2==0:
                sequence = elem[idx]+elem[idx+1]
                sequences.append(sequence)
            else:
                sequence = elem[idx+1]+elem[idx]
                sequences.append(sequence)
            to_pop.append(_)
    return sequences, to_pop


def delete_last_interr(inputs_):
    new_input = []
    for elem in inputs_:
        elem_og = elem
        # print(elem, end=" — ")
        if set(elem) != set("?"):
            while elem[-1] == "?":
                elem = elem[:-1]
            # print(elem)
        new_input.append((elem_og, elem))
    return new_input

# els = ["y???y??", "ogy???", "o??r???", "?r?", "???", "????o"]
# new_input = delete_last_interr(els)
# print(new_input)

elem = "???ybr"
# print(len(set(elem)))
# if len(set(elem.replace("?",""))) > elem.count("?") and elem[1] != "?" and elem[0] == "?":
#     old_char = elem[0]
#     sequence = old_char
#     for char in elem[1:]:
#         if char == "?":
#             sequence += old_char
#         else:
#             sequence += char
#             old_char = char
#     sequence = sequence[-1] + sequence[1:-1]

# print(sequence)

def delete_interrogation_devant(elem):
    chars = []
    for char in elem:
        chars.append(char)
    pops = []
    while chars[0] == "?":
        poped = chars.pop(0)
        pops.append(poped)
    return (''.join(chars)), pops

def first_part(input_, testdict2):
    sequences = []
    to_pop = []
    new_input = delete_last_interr(input_)
    # "???yv??" --> vy
    for _, inputs in zip(range(len(new_input)), new_input):
        elem_og, elem = inputs

        if set(elem) != set("?") and "?" in elem :
            if (list(testdict2[_].values())) == [1,1]:
                if len(elem) == 2:
                    sequences, to_pop, _= condition0(sequences, to_pop, _, elem)
            if len(elem) == 3 and elem[1] == "?":
                sequences, to_pop = condition1(sequences, to_pop, _, elem)
            elif len(elem) == 3 and elem[-1] == "?" and elem[0] != "?":
                sequence = elem[:-1]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(elem) == 3 and elem[-1] == "?" and elem[0] == "?":
                sequence = elem[1]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(elem) == 4 and testdict2[_]["?"] == 1:
                sequences, to_pop = condition2(sequences, to_pop, _, elem)
            elif len(elem) == 4 and elem.count("?") == 2 and elem[0] == "?":
                elem = elem[1:]
                if len(elem) == 3 and elem[1] == "?":
                    sequences, to_pop = condition3(sequences, to_pop, _, elem, elem_og)
                if elem[0] == "?":
                    sequence = elem[1:]
                    # print((elem_og, sequence))
                    sequences.append((elem_og, sequence))
                    to_pop.append(_)
            elif len(elem) == 4 and elem.count("?") == 2 and elem[-1] == "?":
                    elem = elem[:-1]
                    if len(elem) == 3 and elem[1] == "?":
                        sequences, to_pop = condition1(sequences, to_pop, _, elem)
            elif len(elem) == 5 and elem.count("?") == 3 and elem[0] == "?" and elem[1] == "?" and elem[3] == "?":
                sequences, to_pop = condition4(sequences, to_pop, _, elem, elem_og)
            elif len(elem) == 4 and elem.count("?") == 2 and elem[0] != "?" and elem[-1] != "?":
                sequence = elem[0] + elem[-1]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(elem) == 4 and elem.count("?") == 1 and elem[2] == "?" and elem[0] != elem[1] and elem[1] == elem[3]:
                sequence = elem[:2]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(elem)==5 and elem[0]=="?" and elem.count("?") == 3 and elem[1] != elem[-1] and elem[1] != "?" and elem[-1] != "?":
                sequence = elem[-1] + elem[1]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(elem) == 7 and elem[0] == elem[-1] and elem[1] != elem[-2] and set(elem[2:-2])==set("?"):
                sequence = elem[-2]+elem[0]+elem[1]
                if sequence[0] == "?": sequence = sequence[1:]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(set(elem)) == 2 and "?" in elem:
                sequence = list(set(elem.replace("?","")))[0]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(elem) == 7 and elem[0] == elem[-1] and set(elem[1:4])==set("?") and elem[-2]=="?":
                sequence = elem[0]+elem[-3]+elem[-3]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif elem[0] != "?" and elem[-1] != "?" and set(elem[1:-1])==set("?") and len(set(elem))==3:
                if len(elem[1:-1])%2==1: sequence = elem[0] + elem[-1] + elem[-1]
                else: sequence = elem[0] + elem[-1]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(set(elem))==3 and elem.count("?") == 2 and elem[0] == elem[1] and elem[0] == "?":
                sequence = elem[2:]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(set(elem))==3 and elem.count("?") == 4 and elem[0] == elem[1] and elem[0] == "?" and elem[0] == elem[3] and elem[3] == elem[4]:
                sequence = elem[2] + elem[-1]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(set(elem.replace("?",""))) > elem.count("?") and elem[0] != "?":
                old_char = elem[0]
                sequence = old_char
                for char in elem[1:]:
                    if char == "?":
                        sequence += old_char
                    else:
                        sequence += char
                        old_char = char
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(set(elem.replace("?",""))) > elem.count("?") and elem[1] != "?" and elem[0] == "?":
                old_char = elem[0]
                sequence = old_char
                for char in elem[1:]:
                    if char == "?":
                        sequence += old_char
                    else:
                        sequence += char
                        old_char = char
                sequence = sequence[-1] + sequence[1:-1]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(elem) == 6 and elem[0] != elem[1] and elem[0] != elem[-1] and set(elem[2:-1])==set("?") and elem[0] != "?":
                sequence = elem[0]+elem[1]+elem[-1]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif elem[0] == elem[2] and elem[0] != "?" and elem[0] != elem[-1] and set(elem[3])==set("?") and set(elem[4])==set("?") and set(elem[1]) == set("?") and len(elem)%2==0:
                sequence = elem[0]+elem[-1]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(set(elem.replace("?",""))) > elem.count("?") and set(elem[:1])==set("?") and elem.count("?") == 2:
                sequence = elem[2:]
                # print((elem_og, sequence))
                # sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif len(elem) == 7 and elem[0] == elem[2] and elem[2] == "?" and elem[1] != elem[3] and elem[3] != elem[-1] and set(elem[4:-1])==set("?"):
                sequence = elem[3]+elem[1]+elem[-1]+elem[3]
                # print((elem_og, sequence))
                # sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif elem[0] == elem[1] and elem[1] == "?" and set(elem[3:-2]) == set("?") and elem[-1] != elem[2] and elem[2] != "?" and elem.count("?")%2==0:
                sequence = elem[2]+elem[-1]
                # print((elem_og, sequence))
                # sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif elem[0] != elem[1] and elem[0] != "?" and elem[1] != "?" and elem[1] == elem[-1] and len(elem[2:-1])==4 and len(set(elem))==3:
                sequence = elem[:1]+elem[1]+elem[1]+elem[1]
                # print((elem_og, sequence))
                # sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif elem[-3] != "?" and elem[-1] != elem[-3] and elem[-3] !="?" and len(set(elem))==3 and set(elem[:-3])==set("?"):
                if len((elem[:-3]))%2==0:
                    sequence = elem[-1]+elem[-3]+elem[-1]
                    # print((elem_og, sequence))
                    # sequences.append((elem_og, sequence))
                    to_pop.append(_)
                else:
                    sequence = elem[-1]+elem[-1]+elem[-3]
                    # print((elem_og, sequence))
                    # sequences.append((elem_og, sequence))
                    to_pop.append(_)
            elif elem[0] == elem[-1] and elem[0] != "?" and elem[-2]==elem[-3] and set(elem[1:4])==set("?"):
                    sequence = elem[0]+elem[-2]+elem[-2]
                    # print((elem_og, sequence))
                    # sequences.append((elem_og, sequence))
                    to_pop.append(_)
            elif elem[0] == elem[-1] and elem[1] != "?" and elem[0] != elem[1] and set(elem[2:-1])==set("?") and len((elem[2:-1]))==3:
                    sequence = elem[0]+elem[1]+elem[0]
                    # print((elem_og, sequence))
                    # sequences.append((elem_og, sequence))
                    to_pop.append(_)
            elif len(set(elem)) == 3 and elem[0] == "?" and elem[-2] == elem[0] and elem[1] == elem[3] and elem[1] == elem[-1] and elem[-2] == "?":
                    sequence = elem[2]+elem[1]
                    # print((elem_og, sequence))
                    # sequences.append((elem_og, sequence))
                    to_pop.append(_)
            elif len(set(elem)) == 3 and elem[0] != "?" and elem[0] == elem[1] and elem[0] == elem[-1] and elem[2] != "?" and elem[2] != elem[0] and set(elem[3:-1])==set("?") :
                sequence = elem[:3]
                # print((elem_og, sequence))
                sequences.append((elem_og, sequence))
                to_pop.append(_)
            elif set(elem[:3])==set("?") and len(set(elem[3:]))> 1 and "?" not in set(elem[3:]):
                if len(elem[3:])==2:
                    sequence = elem[-1]+elem[-2]
                    # print((elem_og, sequence))
                    sequences.append((elem_og, sequence))
                    to_pop.append(_)
                elif len(elem[3:])==3:
                    sequence = elem[3:]
                    # print((elem_og, sequence))
                    sequences.append((elem_og, sequence))
                    to_pop.append(_)
                elif len(elem[3:])>3 and elem[-1] == elem[-3]:
                    sequence = elem[-1]+elem[-2]+elem[-3]+elem[3:-3]
                    # print((elem_og, sequence))
                    sequences.append((elem_og, sequence))
                    to_pop.append(_)
                else:
                    sequence = elem[-3:]+elem[-4]
                    # print((elem_og, sequence))
                    sequences.append((elem_og, sequence))
                    to_pop.append(_)
            elif elem[0] != "?" and elem[0] != elem[3] and elem[3] == elem[4] and set(elem[1:4]) == set("?"):
                if len(elem)==7:
                    sequence = elem[0]+elem[-2]+elem[-1]*2
                    # print((elem_og, sequence))
                    sequences.append((elem_og, sequence))
                    to_pop.append(_)
                elif len(elem)==8:
                    if elem[-2] != "?" and elem[-3] == "?":
                        sequence = elem[0] + elem[-2] + elem[-2] + elem[-1]
                        # print((elem_og, sequence))
                        sequences.append((elem_og, sequence))
                        to_pop.append(_)
                    else:
                        if elem[0] == elem[-1]:
                            sequence = elem[0] + elem[-3:]
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)
                        else:
                            sequence = elem[0] + elem[-3]*2 + elem[-1]
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)
            elif elem[0] == "?" and elem[1] != "?" and (set(elem[2:-2])==set("?") or set(elem[2:-3])==set("?")):
                if elem[1]==elem[-1]:
                    if ("?" not in elem[2:-2] or "?" not in elem[2:-3]):
                        sequence = elem[-2] + elem[-1]*2
                        # print((elem_og, sequence))
                        sequences.append((elem_og, sequence))
                        to_pop.append(_)
                    elif set(elem[2:-2])==set("?"):
                        if len(elem)== 7:
                            sequence = elem[-1]*2 + elem[-2]
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)
                        elif len(elem)==8:
                            sequence = elem[-2] + elem[-1]
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)

            elif elem[0] == "?" and len(set(elem)) == 3 and elem[-2] != "?" and elem.count(elem[-2]) == 1 and elem.count(elem[-1]) == 1:
                if len(elem)%2==0:
                    sequence = elem[-2:]
                    # print((elem_og, sequence))
                    sequences.append((elem_og, sequence))
                    to_pop.append(_)
                else:
                    sequence = elem[-1]+elem[-2]
                    # print((elem_og, sequence))
                    sequences.append((elem_og, sequence))
                    to_pop.append(_)
            elif elem[0] == "?" and len(set(elem)) == 3:
                myliste = list(set(elem))
                myliste.remove("?")
                if elem.count(myliste[0])==1 and elem.count(myliste[1])==1:
                    chars, poped = delete_interrogation_devant(elem)
                    if len(chars)%2 == 0 and len(poped)%2 == 0:
                        sequence = chars[0]+chars[-1]
                        # print((elem_og, sequence))
                        sequences.append((elem_og, sequence))
                        to_pop.append(_)
                    else:
                        if len(poped)%2==0:
                            sequence = chars[-1]+chars[-1]+chars[0]
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)
                        else:
                            sequence = chars[0]+chars[-1]+chars[-1]
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)
                else:
                    chars, poped = delete_interrogation_devant(elem)
                    # print(chars)
                    if len(chars) == 4 and chars[0] == chars[2]:
                        if len(poped)%2==0:
                            sequence = chars[0]+(chars[1] if chars[1] !="?" else chars[-1])
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)
                        else:
                            sequence = (chars[1] if chars[1] !="?" else chars[-1])+chars[0]
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)
                    elif len(chars) == 4 and chars[0] == chars[1]:
                        if len(poped)%2==0:
                            sequence = chars[0]*2+chars[-1]*2
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)
                        elif len(poped)==1:
                            sequence = chars[-1]+chars[0]*3
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)

                        elif len(poped)==3:
                            sequence = chars[0]*2+chars[-1]+chars[0]
                            # print((elem_og, sequence))
                            sequences.append((elem_og, sequence))
                            to_pop.append(_)

                    else:
                        if chars[0] == chars[-1] and chars[-2] != "?" and chars.count(chars[-2])==1:
                            if len(chars) == 4:
                                if len(poped)%3==0:
                                    sequence = chars[0]+chars[-2]*2
                                    # print((elem_og, sequence))
                                    sequences.append((elem_og, sequence))
                                    to_pop.append(_)
                                elif len(poped)==4:
                                    sequence = chars[-2]+chars[0]+chars[-2]
                                    # print((elem_og, sequence))
                                    sequences.append((elem_og, sequence))
                                    to_pop.append(_)
                                elif len(poped)==2:
                                    sequence = chars[-2]*2+chars[0]
                                    # print((elem_og, sequence))
                                    sequences.append((elem_og, sequence))
                                    to_pop.append(_)
                            else:
                                sequence = chars[0]+chars[-2]+chars[0]*3
                                # print((elem_og, sequence))
                                sequences.append((elem_og, sequence))
                                to_pop.append(_)
                        else:
                            if len(chars)== 4:
                                if chars[1] == chars[-1]:
                                    if len(poped)%2==0:
                                        sequence = chars[0]+chars[1]
                                        # print((elem_og, sequence))
                                        sequences.append((elem_og, sequence))
                                        to_pop.append(_)
                                    else:
                                        sequence = chars[1]+chars[0]
                                        # print((elem_og, sequence))
                                        sequences.append((elem_og, sequence))
                                        to_pop.append(_)
                                else:
                                    if chars[-2]=="?":
                                        if len(poped)==1:
                                            sequence = chars[1]+chars[0]+chars[1]
                                            # print((elem_og, sequence))
                                            sequences.append((elem_og, sequence))
                                            to_pop.append(_)
                                        else:
                                            if len(poped)==2:
                                                sequence = chars[1]*2+chars[0]
                                                # print((elem_og, sequence))
                                                sequences.append((elem_og, sequence))
                                                to_pop.append(_)
                                    else:
                                        if len(poped)==2:
                                            sequence = chars[-1]*2+chars[0]*2
                                            # print((elem_og, sequence))
                                            sequences.append((elem_og, sequence))
                                            to_pop.append(_)
                            else:
                                if len(chars)== 5:
                                    if chars[2]==chars[-1] and chars.count("?")==2:
                                        if len(poped)%3==0:
                                            sequence = chars[0]+chars[2]*2
                                            # print((elem_og, sequence))
                                            sequences.append((elem_og, sequence))
                                            to_pop.append(_)
                                        elif len(poped)%2==0:
                                            sequence = chars[2]*2+chars[0]
                                            # print((elem_og, sequence))
                                            sequences.append((elem_og, sequence))
                                            to_pop.append(_)
                                    elif chars.count("?")==2 and chars[0]==chars[-1]:
                                        if "?" != chars[2]:
                                            if len(poped)==2:
                                                sequence = chars[0]+chars[2]+chars[0]
                                                # print((elem_og, sequence))
                                                sequences.append((elem_og, sequence))
                                                to_pop.append(_)
                                        else:
                                            sequence = chars[1]+chars[0]
                                            # print((elem_og, sequence))
                                            sequences.append((elem_og, sequence))
                                            to_pop.append(_)

                                    else:
                                        if chars[1]==chars[-1]:
                                            if len(poped)==1:
                                                sequence = chars[1]+chars[0]+chars[1]
                                                # print((elem_og, sequence))
                                                sequences.append((elem_og, sequence))
                                                to_pop.append(_)
                                            else:
                                                sequence = chars[0]+chars[1]
                                                # print((elem_og, sequence))
                                                sequences.append((elem_og, sequence))
                                                to_pop.append(_)

                                        elif chars[0]==chars[-1]:
                                            if chars.count(chars[0])==2:
                                                if len(poped)==2:
                                                    sequence = chars[0]+chars[1]
                                                    # print((elem_og, sequence))
                                                    sequences.append((elem_og, sequence))
                                                    to_pop.append(_)
                                                else:
                                                    sequence = chars[1]+chars[0]
                                                    # print((elem_og, sequence))
                                                    sequences.append((elem_og, sequence))
                                                    to_pop.append(_)
                                            else:
                                                sequence = chars[0]*2+chars[0]+chars[1]
                                                # print((elem_og, sequence))
                                                sequences.append((elem_og, sequence))
                                                to_pop.append(_)

                                        else:
                                            if chars[0]==chars[1]:
                                                if len(poped)==1:
                                                    sequence = chars[-1]+chars[0]*4
                                                    # print((elem_og, sequence))
                                                    sequences.append((elem_og, sequence))
                                                    to_pop.append(_)

                                                elif len(poped)==2:
                                                    sequence = chars[0]+chars[-1]+chars[0]*3
                                                    # print((elem_og, sequence))
                                                    sequences.append((elem_og, sequence))
                                                    to_pop.append(_)

                                                elif len(poped)==3:
                                                    sequence = chars[0]*2+chars[-1]+chars[0]*2
                                                    # print((elem_og, sequence))
                                                    sequences.append((elem_og, sequence))
                                                    to_pop.append(_)
                                            else:
                                                sequence = chars[-1]+chars[0]*2
                                                # print((elem_og, sequence))
                                                sequences.append((elem_og, sequence))
                                                to_pop.append(_)
                                else:
                                    if len(chars)== 6:
                                        if chars[4]=="?" and chars[2]=="?" and chars[3]=="?":
                                            if chars[0]==chars[1]:
                                                if len(poped)==1:
                                                    sequence = chars[-1]+chars[0]*2
                                                    # print((elem_og, sequence))
                                                    sequences.append((elem_og, sequence))
                                                    to_pop.append(_)
                                            else:
                                                if len(poped)==2:
                                                    sequence = chars[-1]*2+chars[0]
                                                    # print((elem_og, sequence))
                                                    sequences.append((elem_og, sequence))
                                                    to_pop.append(_)
                                                elif len(poped)==1:
                                                    sequence = chars[-1]+chars[0]+chars[-1]
                                                    # print((elem_og, sequence))
                                                    sequences.append((elem_og, sequence))
                                                    to_pop.append(_)
                                                else: pass
                                        else:
                                            print(elem_og, chars)




                            ""





            # ?r???v?
            # ??o???y
            # elif elem[0] == "?" and len(set(elem)) == 3: 
            #     c = -1
            #     for char in elem:
            #         if char != "?":
            #             if c == -1: pass
            #             else: break
            #         else: c+= 1
            #     if c == 3:
            #         print(elem)





                    # elif len(set(elem))==3 and elem[-2] != "?":
                    #     sequence = elem[-2] + elem[-1]*4
                    #     print((elem_og, sequence))
                    #     sequences.append((elem_og, sequence))
                    #     to_pop.append(_)

                    # else:
                    #     print(elem)



















            # elif elem.count("?") < len(set(elem.replace("?",""))) and elem_og[-1]=="?":
            #     old = elem[0]
            #     sequence = old
            #     for el in elem[1:]:
            #         if el == "?":
            #             sequence += old
            #         else:
            #             old=el
            #         print((elem_og, sequence))
            #         sequences.append((elem_og, sequence))
            #         to_pop.append(_)
            # elif len(set(elem)) == 3 and "?" in elem:
            #     for i, char in enumerate(elem):
            #         if char != "?" and i != 0:
            #             left = elem[:i]
            #             right = elem[i:]
            #             break
            #     for elem in right[::-1]:
            #         if elem == "?":
            #             right = right.replace(elem, "", 1)
            #     # print(right)
            #     if len(right) == 3 and len(left)==2 and set(right[:2])==set("?") and left[0]=="?":
            #         print(True)
            #         sequence = right[2]+left[1]
            #         print((elem_og, sequence))
            #         sequences.append((elem_og, sequence))
            #         to_pop.append(_)



            #     if len(left) == 3 and left[0] != "?" and left[0] != right[0] and left.count(left[0]) == 1 and right.count(right[0]) == 1 and set(right[1:]) == set("?"):
            #         sequence = left[0]+right[0]
            #         # print((elem_og, sequence))
            #         sequences.append((elem_og, sequence))
            #         to_pop.append(_)

            #             # print((left, right))
                        # break
                # if len(left)




            #     # sequence = elem.replace("?", elem[-1])
            #     sequences.append((elem, sequence))
            #     # print(elem, sequence)
            #     to_pop.append(_)

            else:
                if len(list(set(elem.replace("?","")))) == 1:
                    sequences, to_pop = condition5(sequences, to_pop, _, elem)
                else:
                    del testdict2[_]["?"]
                    count = 0
                    if len(testdict2[_]) == 2 and (list(testdict2[_].values())) == [1,1]:
                        sequences, to_pop = condition6(sequences, to_pop, _, elem, count)

        elif set(elem) == set("?"):
            sequence = "r"
            sequences.append((elem, sequence))
            # print(elem, sequence)
            to_pop.append(_)
        else:
            sequence = elem
            sequences.append((elem, sequence))
            to_pop.append(_)


    return sequences, to_pop


def second_part(input_, sequences, testdict):
    for _, elem in enumerate(input_):
        elem_og = elem
        print(elem, end=": ")
        if "?" not in elem:
            sequence = elem
            print(sequence) # "or"
            sequences.append((elem_og, sequence))
            next

        elif elem[0] != "?":
            letter = elem[0]
            list_tmp = (elem.replace(letter," ").split())
            if len(list_tmp) > 1 and len(set(list_tmp)) == 1:
                sequence = ("r"+list_tmp[0])
                print(sequence) # 'rgbrgbrgbr'
                sequences.append((elem_og, sequence))
            elif set(list_tmp[0]) == set("?"):
                sequence = elem[0]
                print(sequence) # "r???"
                sequences.append((elem_og, sequence))
            else:
                interrog = testdict[_]["?"]
                c = 0
                start = elem[0]
                word =str()
                for i, char in enumerate(elem):
                    if char == "?":
                        testdict[_][char] -= 1
                        c+=1
                        word += char
                    else:
                        testdict[_][char] -= 1
                        if c > 0: c+=1
                        word += char

                    if char == start and c > 0:
                        break
                    # print(testdict[_], end="..")

                if i == len(elem):
                    if testdict[_][char] == 0: del testdict[_][char]
                    if testdict[_]["?"] >= 0 and len(testdict[_])==2:
                        sequence = elem[:interrog]
                        break
                    # print(testdict[_], end="..")

                    del testdict[_]["?"]
                    char = (list(testdict[_].keys())[0])
                    sequence = elem_og[:len(sequence)].replace("?", char)
                    sequence = sequence.replace("?", char)
                    sequences.append((elem_og, sequence))
                    print(sequence) # 'o??v???y'

                else:
                    word = (word[:-1])
                    print(word, end = " — " )
                    tmpdict = {}
                    for p, cha in enumerate(word):
                        if cha != "?":
                            if cha in tmpdict: tmpdict[cha].append(p)
                            else: tmpdict[cha] = p

                    if len(word)%2 == 0:
                        count = 0
                        for v in tmpdict.values():
                            count -= v
                        count = count + 1  # to account for range distance: idx4 - idx0 = 4 inclusive, or = 3 steps to go from idx0 to idx4
                        if count%2==0 and len(tmpdict) == 2:
                            sequence = "".join(list(tmpdict.keys()))
                        elif count%3==0 and len(tmpdict) == 2:
                            l = list(tmpdict.keys())
                            # l.remove(elem[0])
                            sequence = l[0] + l[1]*2
                            print(sequence)
                            sequences.append((elem_og, sequence)) # o???g?o?

        else:
            elem_bis = elem.replace("?", "")
            elem_og = elem
            if len(elem_bis) > 1 :
                if len(elem) - len(elem_bis) == 1:
                    sequence = elem_bis
                    print(sequence) # '?rv'
                    sequences.append((elem_og, sequence))

                else:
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

                        if testdict[_]["?"] >= 0 and len(testdict[_])==2:
                            sequence = elem
                            break
                    sequence = return_sequence_without_extra_exclam(sequence)
                    # print(sequence, end ="..")
                    del testdict[_]["?"]
                    char = (list(testdict[_].keys())[0])
                    sequence = elem_og[:len(sequence)].replace("?", char)
                    print(sequence) # '??bg?v??'
                    sequences.append((elem_og, sequence))
            elif len(elem_bis) == 1:
                sequence = elem_bis[0]
                print(sequence) # '??b?????'
                sequences.append((elem_og, sequence))
            else:
                sequence = "r"
                print(sequence) # '???'
                sequences.append((elem_og, sequence))

    print()
    seqs = []
    for i, elem in enumerate(sequences):
        elem_og, sequence = elem
        if len(set(elem_og)) == 1:
            sequences.pop(i)
            sequences.insert(i, elem_og[0])
            seqs.append(len(elem_og[0]))
        else: seqs.append(len(elem_og))
    return sequences, seqs

def final():
    for i, elem in enumerate(sequences):
        if set(elem) == 1:
            sequences.pop(i)
            sequences.insert(elem[0])

    print()
    return (sum(seqs))

testdict = create_testdict(input_)
testdict2 = testdict.copy()
print(len(input_))
# print()
sequences, to_pop = first_part(input_, testdict2)
# print(len(input_) - len(to_pop))
print()
to_pop = list(set(to_pop))
print(len(input_) - len(to_pop))
for idx in to_pop[::-1]:
    input_.pop(idx)

i = 0
for elem in input_:
    print(elem)
    i+=1
    if i >20:
        break

# sequences, seqs = second_part(input_, sequences, testdict)
