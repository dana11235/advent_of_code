board = []
for line in open("input.txt"):
    board.append(line.strip())

ylen = len(board)
xlen = len(board[0])

num_squares = 0

used = set()


def in_bounds_and_set(point):
    return (
        point[0] < ylen
        and point[0] >= 0
        and point[1] < xlen
        and point[1] >= 0
        and board[point[0]][point[1]] == "#"
    )


for yindex, line in enumerate(board):
    for xindex, char in enumerate(line):
        if char == "#":
            for len in range(1, ylen):
                for first in range(len):
                    second = len - first
                    point2 = (yindex + first, xindex + second)
                    point3 = (yindex + second, xindex - first)
                    point4 = (
                        yindex + first + second,
                        xindex + second - first,
                    )
                    if (
                        in_bounds_and_set(point2)
                        and in_bounds_and_set(point3)
                        and in_bounds_and_set(point4)
                    ):
                        num_squares += 1

print(num_squares)
