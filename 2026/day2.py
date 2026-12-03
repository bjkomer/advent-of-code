
def solution(part1=True):
    dist_map = {}
    for i, c1 in enumerate("roygbv"):
        for j, c2 in enumerate("roygbv"):
            if i == j:
                dist_map[(c1, c2)] = 6
            else:
                dist_map[(c1, c2)] = (j - i) % 6
    cur = "r"
    dist = 0
    with open("day2_input.txt", "r") as f:
        program = f.read()[:-1]
        if not part1:
            def order(c):
                if c == "r":
                    return 0
                elif c == "v":
                    return 1
                elif c == "b":
                    return 2
                elif c == "g":
                    return 3
                elif c == "y":
                    return 4
                elif c == "o":
                    return 5
            program = sorted(list(program), key=order)
        for c in program:
            dist += dist_map[(cur, c)]
            cur = c
    return dist


print(solution(part1=True))
print(solution(part1=False))
