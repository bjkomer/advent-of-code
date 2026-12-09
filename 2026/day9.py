import numpy as np


char_to_id = {
    ".": 0,
    "|": 1,
    "-": 2,
    "F": 3,
    "7": 4,
    "L": 5,
    "J": 6,
    "#": 7,
}

id_to_print= {
    0: 0,
    1: 2,
    2: 3,
    3: 5,
    4: 7,
    5: 11,
    6: 13,
    7: 0,
}

id_to_char = [".", "|", "-", "F", "7", "L", "J", "#"]

char_to_print = {
    ".": 0,
    "|": 2,
    "-": 3,
    "F": 5,
    "7": 7,
    "L": 11,
    "J": 13,
}

print_to_char = {
    0: ".",
    2: "|",
    3: "-",
    5: "F",
    7: "7",
    11: "L",
    13: "J",
}

piece_shape = {
    "ud": char_to_id["|"],
    "ul": char_to_id["J"],
    "ur": char_to_id["L"],
    "dl": char_to_id["7"],
    "dr": char_to_id["F"],
    "lr": char_to_id["-"],
    "du": char_to_id["|"],
    "lu": char_to_id["J"],
    "ru": char_to_id["L"],
    "ld": char_to_id["7"],
    "rd": char_to_id["F"],
    "rl": char_to_id["-"],
}

inv_dir = {
    "ud": "lr",
    "ul": "dr",
    "ur": "dl",
    "dl": "ur",
    "dr": "ul",
    "lr": "ud",
    "du": "lr",
    "lu": "dr",
    "ru": "dl",
    "ld": "ur",
    "rd": "ul",
    "rl": "ud",
}


def possible_piece(up, down, left, right):
    # possibilities for each direction are:
    #  -1: can't connect
    #   0: can connect
    #  +1: must connect
    # piece will be placed if:
    #  can't connect == 2
    #  must connect == 2
    #  must connect == 1 and can connect == 1

    c_up = -1
    c_down = -1
    c_left = -1
    c_right = -1

    cant = ""
    can = ""
    must = ""

    if up in [1, 3, 4]:
        c_up = 1
        must += "u"
    elif up == 0:
        c_up = 0
        can += "u"
    else:
        cant += "u"
    
    if down in [1, 5, 6]:
        c_down = 1
        must += "d"
    elif down == 0:
        c_down = 0
        can += "d"
    else:
        cant += "d"

    if left in [2, 3, 5]:
        c_left = 1
        must += "l"
    elif left == 0:
        c_left = 0
        can += "l"
    else:
        cant += "l"

    if right in [2, 4, 6]:
        c_right = 1
        must += "r"
    elif right == 0:
        c_right = 0
        can += "r"
    else:
        cant += "r"

    if len(must) == 2:
        return piece_shape[must]
    elif len(cant) == 2:
        return piece_shape[inv_dir[cant]]
    elif len(must) == 1 and len(can) == 1:
        return piece_shape[must + can]
    else:
        return 0

def get_cost(grid):
    cost = 0
    for i in range(1, grid.shape[0] - 1):
        for j in range(1, grid.shape[1] - 1):
            cost += (1 + (i-1) + (j-1)*1000)*id_to_print[grid[i, j]]

    return cost


def solution(part1=True):
    with open("day9_input.txt", "r") as f:
        str_grid = f.readlines()
        # Make the grid larger for a border of '#'
        # So edges don't need a special case
        grid = np.ones((len(str_grid)+2, len(str_grid[0]) - 1 + 2)) * char_to_id["#"]
        for i in range(grid.shape[0]-2):
            for j in range(grid.shape[1]-2):
                grid[i+1, j+1] = char_to_id[str_grid[i][j]]

    # Keep checking each space for any connection that must go there
    # When no changes are made, return the cost
    change = True
    while change:
        change = False
        for i in range(1, grid.shape[0] - 1):
            for j in range(1, grid.shape[1] - 1):
                if grid[i, j] == 0:
                    grid[i, j] = possible_piece(
                        up=grid[i-1, j],
                        down=grid[i+1, j],
                        left=grid[i, j-1],
                        right=grid[i, j+1],
                    )
                    if grid[i, j] != 0:
                        change = True
    if part1:
        return get_cost(grid)
    else:
        # New pieces must be valid, and also not create sub-loops
        # There might be a method of determining where each exposed
        # end must eventually connect based on wires not crossing
        # and also not forming early loops
        # there also needs to be a space filling mechanism in addition
        # to knowing where the wires will connect

        # Might be able to 'sodoku' solve it by placing all possibilites
        # and then eliminating any that become invalid in all worlds
        # Once that is done, split the worlds based on a choice and
        # see which one simplifies to a valid configuration
        pass

print(solution(part1=True))
print(solution(part1=False))

