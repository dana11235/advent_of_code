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


def maybe_apply(op, num):
    result = apply(op, num)
    if result > 9999:
        return num
    else:
        return result


computed = set()


distinct = set()

for i in range(len(ops)):
    distinct.add(apply(ops[i], 0))

while computed != distinct:
    new_distinct = distinct.copy()
    for i in distinct:
        if i not in computed:
            computed.add(i)
            for j in range(len(ops)):
                new_distinct.add(maybe_apply(ops[j], i))
    distinct = new_distinct


print(sum(distinct))
