barcode = ""
for piece in open("input.txt"):
    barcode += piece.strip()
print(barcode)

positions = {}
for chunk_len in range(1, len(barcode) + 1):
    found = True
    piece = barcode[:chunk_len]
    for index, char in enumerate(barcode):
        chunk_pos = index % chunk_len
        if char != "?":
            if chunk_pos not in positions:
                positions[chunk_pos] = char
            elif char != positions[chunk_pos]:
                found = False
                positions = {}
                break
    if found:
        print(chunk_len)
        break
