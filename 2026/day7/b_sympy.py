import sympy as sp

INSTRUCTIONS = {"a": []}
values = {}


def get_type(curr):
    if curr[1] == "is" and curr[2] == "between":
        return "between"
    elif curr[1] == "is" and curr[2] == "at":
        return "at"
    else:
        return "from"


# GSDJD is at 17113,14968
# RGFCQC is between NFGD and SS
# HMQSVW is +12,-178 from WQQSD

# GSDJD = 17113,14968
# HMQSW - WQQSD = X,Y
# 2 * RGFCQC - NFGD - SS = 0

VARIABLES = {"x": {}, "y": {}}
X_EQUATIONS = []
Y_EQUATIONS = []


def get_var(value, coord):
    if value not in VARIABLES[coord]:
        VARIABLES[coord][value] = sp.symbols(value)
    return VARIABLES[coord][value]


def add_from(instruction):
    first_x = get_var(instruction[0], "x")
    first_y = get_var(instruction[0], "y")
    second_x = get_var(instruction[4], "x")
    second_y = get_var(instruction[4], "y")

    x_val, y_val = [int(num) for num in instruction[2].split(",")]
    X_EQUATIONS.append(sp.Eq(first_x - second_x, x_val))
    Y_EQUATIONS.append(sp.Eq(first_y - second_y, y_val))


def add_at(instruction):
    x_eq = get_var(instruction[0], "x")
    y_eq = get_var(instruction[0], "y")
    x_val, y_val = [int(num) for num in instruction[3].split(",")]
    X_EQUATIONS.append(sp.Eq(x_eq, x_val))
    Y_EQUATIONS.append(sp.Eq(y_eq, y_val))


def add_between(instruction):
    first_x = get_var(instruction[0], "x")
    first_y = get_var(instruction[0], "y")
    second_x = get_var(instruction[3], "x")
    second_y = get_var(instruction[3], "y")
    third_x = get_var(instruction[5], "x")
    third_y = get_var(instruction[5], "y")

    X_EQUATIONS.append(sp.Eq(2 * first_x - second_x - third_x, 0))
    Y_EQUATIONS.append(sp.Eq(2 * first_y - second_y - third_y, 0))


TEST_INSTRUCTIONS = ["SHOVEL is between X and Z", "Z is +12,-12 from X", "X is at 0,4"]

# X = 0,4
# Z - X = 12,-12
# 2 * SHOVEL - X - Z = 0
# X = 0
# Z = 12
# 2 * SHOVEL = 12
# SHOVEL = 6


# for line in TEST_INSTRUCTIONS:
for line in open("input.txt"):
    instruction = line.strip().split(" ")
    type = get_type(instruction)
    if type == "at":
        add_at(instruction)
    elif type == "between":
        add_between(instruction)
    else:
        add_from(instruction)

# print(VARIABLES)
# print(X_EQUATIONS)
x_variables = tuple(VARIABLES["x"].values())
y_variables = tuple(VARIABLES["y"].values())
# print(x_variables)
# print(y_variables)
solution_x = sp.linsolve(X_EQUATIONS, x_variables)
solution_y = sp.linsolve(Y_EQUATIONS, y_variables)
print(
    tuple(solution_x)[0][x_variables.index(VARIABLES["x"]["X"])],
    tuple(solution_y)[0][y_variables.index(VARIABLES["y"]["X"])],
)
