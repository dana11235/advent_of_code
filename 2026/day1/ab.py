counts = {}
for line in open("input.txt"):
    num = int(line)
    if num in counts:
        counts[num] += 1
    else:
        counts[num] = 1

sorted_items = sorted(counts.items(), key=lambda item: -item[1])
print(sorted_items[0][0] * sorted_items[1][0] * sorted_items[2][0])

print(sorted_items[-1][0] * sorted_items[-2][0] * sorted_items[-3][0])
