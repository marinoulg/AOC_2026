input_="puzzle_input"
input_="example"

input_ = open(f"day_8/{input_}.txt", "r").read().split("\n")
print(input_)

password_chars = {}
for elem in input_:
    if "Seed" in elem:
        seed = (elem.split(": "))[1]
        password_chars["seed"] = seed
    elif "start" in elem:
        start = (elem.split(": "))[1]
        start = int(start)
        password_chars["start"] = start
    elif "length" in elem:
        length = (elem.split(": "))[1]
        length = int(length)
        password_chars["length"] = length


print(password_chars)
print()
seed_copy = password_chars["seed"]
length = password_chars["length"]
start = password_chars["start"]

i = 0
for i in range(length+start):
    for elem in (seed_copy[i:2*i+1])[::-1]:
        seed_copy+=elem

print(seed_copy[:start+length])
answer = seed_copy[start-1:start+length] # start-1 bc first idx == 0
print(answer)

# dqgcpfcbfqgcbvdqg — That's not the right answer.
