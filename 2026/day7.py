
def solution(part1=True):
    goal = "SHOVEL" if part1 else "X"
    locs = {}
    offsets = {}
    betweens = {}
    with open("day7_input.txt", "r") as f:
        for l in f.readlines():
            if "is between" in l:
                base, pair = l[:-1].split(" is between ")
                p1, p2 = pair.split(" and ")
                betweens[(p1, p2)] = base
            elif "is at" in l:
                base, coord = l[:-1].split(" is at ")
                x, y = coord.split(",")
                locs[base] = (int(x), int(y))
            else:
                base, dist = l[:-1].split(" is ")
                offset, ref = dist.split(" from ")
                x, y = offset.split(",")
                offsets[ref] = (base, int(x), int(y))

    while goal not in locs:
        lens = len(offsets) + len(betweens)
        for req in list(offsets.keys()):
            if req in locs:
                base, x, y = offsets[req]
                nx = locs[req][0] + x
                ny = locs[req][1] + y
                locs[base] = (nx, ny)
                del offsets[req]
            elif offsets[req][0] in locs:
                base, x, y = offsets[req]
                nx = locs[base][0] - x
                ny = locs[base][1] - y
                locs[req] = (nx, ny)
                del offsets[req]
        for req in list(betweens.keys()):
            if req[0] in locs and req[1] in locs:
                base = betweens[req]
                nx = (locs[req[0]][0] + locs[req[1]][0]) / 2
                ny = (locs[req[0]][1] + locs[req[1]][1]) / 2
                locs[base] = (nx, ny)
                del betweens[req]
            elif req[0] in locs and betweens[req] in locs:
                dx = locs[betweens[req]][0] - locs[req[0]][0]
                dy = locs[betweens[req]][1] - locs[req[0]][1]
                nx = locs[betweens[req]][0] + dx
                ny = locs[betweens[req]][1] + dy
                locs[req[1]] = (nx, ny)
                del betweens[req]
            elif req[1] in locs and betweens[req] in locs:
                dx = locs[betweens[req]][0] - locs[req[1]][0]
                dy = locs[betweens[req]][1] - locs[req[1]][1]
                nx = locs[betweens[req]][0] + dx
                ny = locs[betweens[req]][1] + dy
                locs[req[0]] = (nx, ny)
                del betweens[req]
        if lens == len(offsets) + len(betweens):
            raise NotImplementedError("Solve with day7_sympy.py instead")

    return locs[goal]

print(solution(part1=True))
print(solution(part1=False))

