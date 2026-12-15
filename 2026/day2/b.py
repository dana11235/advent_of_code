mappings = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
reverse_mappings = {0: "r", 1: "o", 2: "y", 3: "g", 4: "b", 5: "v"}


def get_color(last, offset):
    return reverse_mappings[(mappings[last] - offset) % 6]


def calc_max_dist(input):
    colors = {"r": 0, "o": 0, "y": 0, "g": 0, "v": 0, "b": 0}
    for char in input:
        colors[char] += 1

    last = "r"
    dist = 0
    while True:
        if colors[last] > 0:
            dist += 6
            colors[last] -= 1
        elif colors[get_color(last, 1)] > 0:
            dist += 5
            curr = get_color(last, 1)
            colors[curr] -= 1
            last = curr
        elif colors[get_color(last, 2)] > 0:
            dist += 4
            curr = get_color(last, 2)
            colors[curr] -= 1
            last = curr
        elif colors[get_color(last, 3)] > 0:
            dist += 3
            curr = get_color(last, 3)
            colors[curr] -= 1
            last = curr
        elif colors[get_color(last, 4)] > 0:
            dist += 2
            curr = get_color(last, 4)
            colors[curr] -= 1
            last = curr
        elif colors[get_color(last, 5)] > 0:
            dist += 1
            curr = get_color(last, 5)
            colors[curr] -= 1
            last = curr
        else:
            break

    return dist


for line in open("input.txt"):
    print(calc_max_dist(line))
