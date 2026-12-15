connections = {}

for line in open("input.txt"):
    start, ends = line.strip().split("-")
    ends = ends.split(",")
    if start not in connections:
        connections[start] = ends
    else:
        connections[start] += ends

    for end in ends:
        if end not in connections:
            connections[end] = [start]
        else:
            connections[end] += [start]


lens = {2: 0, 3: 0, 4: 0}
first = None
board = []
used = set()
num_items = len(connections.keys())
print("items", num_items)
for connection in connections:
    if len(connections[connection]) == 2:
        first = connection
        break

used.add(first)
last = first
first_row = [first]
while first == last or len(connections[last]) > 2:
    for connection in connections[last]:
        if len(connections[connection]) < 4 and connection not in used:
            last = connection
            break
    first_row.append(last)
    used.add(last)
board.append(first_row)

while len(used) < num_items - len(first_row):
    row = []
    last_row = board[-1]
    for connection in connections[last_row[0]]:
        if connection not in used:
            row.append(connection)
            used.add(connection)
            break

    while len(row) < len(last_row):
        for connection in connections[row[-1]]:
            if connection in connections[last_row[len(row)]] and connection not in used:
                row.append(connection)
                used.add(connection)
                break

    board.append(row)

final_row = []
while len(final_row) < len(board[-1]):
    for connection in connections[board[-1][len(final_row)]]:
        if connection not in used:
            final_row.append(connection)
            used.add(connection)
            break
board.append(final_row)

middle = board[len(board) // 2][len(board[0]) // 2]
print(middle)


def print_board(matrix):
    return
    print("*********")
    for row in matrix:
        print(row)


def print_key_indices(matrix):
    print("*** indices ***")
    key_indices = {}
    for y_index, row in enumerate(matrix):
        for x_index, light in enumerate(row):
            if light in ["1", "2", "3", "2026"]:
                key_indices[int(light)] = [x_index, len(matrix) - y_index - 1]

    diff_x = 47 - key_indices[1][0]
    diff_y = 30 - key_indices[1][1]
    for light in [1, 2, 3, 2026]:
        raw_indices = key_indices[light]
        print(light, raw_indices[0] + diff_x, raw_indices[1] + diff_y)


def rotate(matrix):
    new_matrix = []
    for row in matrix:
        for index, pos in enumerate(row):
            if len(new_matrix) <= index:
                new_matrix.append([])
            new_matrix[index].append(pos)
    for row in new_matrix:
        row.reverse()
    return new_matrix


print("len", len(board[0]), len(board))


print_board(board)
print_key_indices(board)
rot_90 = rotate(board)
print_board(rot_90)
print_key_indices(rot_90)
rot_180 = rotate(rot_90)
print_board(rot_180)
print_key_indices(rot_180)
rot_270 = rotate(rot_180)
print_board(rot_270)
print_key_indices(rot_270)

flipped = []
for row in board:
    copied = row.copy()
    copied.reverse()
    flipped.append(copied)

print_board(flipped)
print_key_indices(flipped)
rot_90 = rotate(flipped)
print_board(rot_90)
print_key_indices(rot_90)
rot_180 = rotate(rot_90)
print_board(rot_180)
print_key_indices(rot_180)
rot_270 = rotate(rot_180)
print_board(rot_270)
print_key_indices(rot_270)
