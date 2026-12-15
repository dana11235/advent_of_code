for line in open("input.txt"):
    ops = [op[1:-1] for op in line.strip().split(" ")]


def apply(op, num):
    if op == "bksp":
        return num // 10
    elif op == "oct":
        return int(oct(num)[2:])
    elif len(op) == 1:
        return num * 10 + int(op[0])
    elif op[1] == "-" and op[2] == ">":
        ch_num = str(num)
        return int(ch_num.replace(op[0], op[3]))
    elif op[0] == "/":
        return num // int(op[1])
    elif op[0] == "*":
        return num * int(op[1])


distinct = set()

for i in range(len(ops)):
    for j in range(len(ops)):
        for k in range(len(ops)):
            distinct.add(apply(ops[k], apply(ops[j], apply(ops[i], 0))))

print(sum(distinct))
