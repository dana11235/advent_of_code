mappings = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}


def calc_dist(input):
    dist = 0
    last = "r"
    for curr in input:
        incr = 0
        if curr == last:
            incr = 6
        elif mappings[curr] > mappings[last]:
            incr = mappings[curr] - mappings[last]
        elif mappings[curr] < mappings[last]:
            incr = 6 - (mappings[last] - mappings[curr])
        dist += incr
        last = curr
    return dist


for line in open("input.txt"):
    print(calc_dist(line))
