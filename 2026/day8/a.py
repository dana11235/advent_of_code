word = None
start = None
length = None
for index, line in enumerate(open("input.txt")):
    line = line.strip().split(": ")[1]
    if index == 0:
        word = line
    elif index == 1:
        start = int(line)
    else:
        length = int(line)

ns = {}
iter_count = 1
while len(word) < (start + length):
    snippet = word[iter_count - 1 : 2 * iter_count - 1][::-1]
    first_n = snippet[0:length]
    if len(first_n) == length:
        if first_n in ns:
            ns[first_n].append(iter_count)
        else:
            ns[first_n] = [iter_count]
    word += snippet
    iter_count += 1

print(word[start - 1 : start + length - 1])
