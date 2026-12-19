instructions = {}
values = {}


def get_type(curr):
    if curr[1] == "is" and curr[2] == "between":
        return "between"
    elif curr[1] == "is" and curr[2] == "at":
        return "at"
    else:
        return "from"


def assign(key, val):
    if key in instructions:
        instructions[key].append(val)
    else:
        instructions[key] = [val]


def retrieve(key, used):
    for value in instructions[key]:
        if get_type(value) == "at" and value not in used:
            return value
    for value in instructions[key]:
        if get_type(value) == "from" and value not in used:
            return value
    for value in instructions[key]:
        if get_type(value) == "between" and value not in used:
            return value


for line in open("input.txt"):
    line = line.strip().split(" ")
    assign(line[0], line)


def parse(VALUE, used):
    print(VALUE)
    if VALUE in values:
        return values[VALUE]
    curr = retrieve(VALUE, used)
    print(curr)
    new_used = used.copy()
    new_used.append(curr)

    type = get_type(curr)
    if type == "at":
        location = [int(piece) for piece in curr[3].split(",")]
        values[VALUE] = location
        return location
    elif type == "between":
        if VALUE == curr[0]:
            first = parse(curr[3], new_used)
            second = parse(curr[5], new_used)
            middle = (
                round((first[0] + second[0]) / 2),
                round((first[1] + second[1]) / 2),
            )
            values[VALUE] = middle
            return middle
        elif VALUE == curr[3]:
            first = parse(curr[0], new_used)
            second = parse(curr[5], new_used)
            middle = (
                round(first[0] - (second[0] - first[0])),
                round(first[1] - (second[1] - first[1])),
            )
            values[VALUE] = middle
            return middle

        elif VALUE == curr[5]:
            first = parse(curr[3], new_used)
            second = parse(curr[0], new_used)
            middle = (
                round(second[0] + (second[0] - first[0])),
                round(second[1] + (second[1] - first[1])),
            )
            values[VALUE] = middle
            return middle
    else:
        if VALUE == curr[0]:
            start = parse(curr[4], new_used)
            offset = [int(piece) for piece in curr[2].split(",")]
            new = [start[0] + offset[0], start[1] + offset[1]]
            values[VALUE] = new
            return new
        else:
            start = parse(curr[0], new_used)
            offset = [int(piece) for piece in curr[2].split(",")]
            new = [start[0] - offset[0], start[1] - offset[1]]
            values[VALUE] = new
            return new


result = parse("SHOVEL", [])
print("SHOVEL", f"{result[0]},{result[1]}")
