total = 0


def get_shortest(barcode, blanks, used):
    if len(blanks) == 0:
        for chunk_len in range(1, len(barcode) + 1):
            found = True
            piece = barcode[:chunk_len]
            for index, char in enumerate(barcode):
                if piece[index % chunk_len] != char:
                    found = False
                    break
            if found:
                return chunk_len
    else:
        blank = blanks[0]
        possibilities = []
        for letter in used:
            new_barcode = barcode[:blank] + letter + barcode[blank + 1 :]
            possibilities.append(get_shortest(new_barcode, blanks[1:], used))
        return min(possibilities)


for barcode in open("input.txt"):
    barcode = barcode.strip()
    used = set()
    blanks = []
    for index, char in enumerate(barcode):
        if char == "?":
            blanks.append(index)
        if char != "?" and char not in used:
            used.add(char)
    if len(blanks) == len(barcode):
        total += 1
    else:
        shortest = get_shortest(barcode, blanks, used)
        total += shortest
print(total)
