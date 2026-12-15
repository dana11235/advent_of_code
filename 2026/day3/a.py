board = []
for line in open("input.txt"):
    board.append(line.strip())

ylen = len(board)
xlen = len(board[0])

num_squares = 0

for yindex, line in enumerate(board):
    for xindex, char in enumerate(line):
        if char == "#":
            num_left = min(ylen - yindex, xlen - xindex)
            for i in range(1, num_left):
                if (
                    board[yindex][xindex + i] == "#"
                    and board[yindex + i][xindex] == "#"
                    and board[yindex + i][xindex + i] == "#"
                ):
                    num_squares += 1
print(num_squares)
