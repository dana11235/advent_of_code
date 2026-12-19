import math

word = None
start = None
length = None
for index, line in enumerate(open("input.txt")):
    line = line.strip().split(": ")[1]
    if index == 0:
        word = line
    elif index == 1:
        start = int(line) + 100000000000000
    else:
        length = int(line)

word_len = len(word)

complete_iterations = math.floor(math.pow(2 * start, 1 / 2))
print("completed iterations", complete_iterations)
index = (
    math.floor(start - (word_len + complete_iterations * (complete_iterations + 1) / 2))
    - 1  # subtract 1 since this is 0 indexed
)
print("index of answer in the next iteration", index)
next_iteration = complete_iterations + 1
print("ni", next_iteration)


iter_count = 1
# Fill out the word such that we have enough letters for the next snippet
# (Technically, only need the segment the answer is in, but this is easier to calculate)
while len(word) < 2 * next_iteration:
    snippet = word[iter_count - 1 : 2 * iter_count - 1][::-1]
    word += snippet
    iter_count += 1


print("wl", len(word))

next_snippet = word[next_iteration - 1 : 2 * next_iteration - 1][::-1]

print(next_snippet[index : index + length])
