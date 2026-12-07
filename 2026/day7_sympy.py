import sympy as sp
from sympy.geometry import Point2D

def solution(part1=True):
    goal = "SHOVEL" if part1 else "X"
    locs = {}
    equations = []
    variables = []
    symbol_set = set()
    with open("day7_input.txt", "r") as f:
        # Generate all symbols first, as well as fixed points
        lines = f.readlines()
        for l in lines:
            if "is between" in l:
                base, pair = l[:-1].split(" is between ")
                p1, p2 = pair.split(" and ")
                symbol_set.add(p1)
                symbol_set.add(p2)
                symbol_set.add(base)
            elif "is at" in l:
                base, coord = l[:-1].split(" is at ")
                x, y = coord.split(",")
                locs[base] = Point2D(int(x), int(y))
            else:
                base, dist = l[:-1].split(" is ")
                offset, ref = dist.split(" from ")
                symbol_set.add(base)
                symbol_set.add(ref)
        # Generate all symbol points
        for s in symbol_set:
            if s not in locs:
                sx, sy = sp.symbols(f"{s}_x {s}_y", real=True)
                variables.append(sx)
                variables.append(sy)
                locs[s] = Point2D(sx, sy)
        # Generate all equations
        for l in lines:
            if "is between" in l:
                base, pair = l[:-1].split(" is between ")
                p1, p2 = pair.split(" and ")
                m = locs[p1].midpoint(locs[p2])
                equations.append(sp.Eq(locs[base].x, m.x))
                equations.append(sp.Eq(locs[base].y, m.y))
            elif "is at" in l:
                pass
            else:
                base, dist = l[:-1].split(" is ")
                offset, ref = dist.split(" from ")
                x, y = offset.split(",")
                m = locs[base] - Point2D(int(x), int(y))
                equations.append(sp.Eq(locs[ref].x, m.x))
                equations.append(sp.Eq(locs[ref].y, m.y))

    sol = sp.solve(equations, variables, dict=True)[0]
    return sol[locs[goal].x], sol[locs[goal].y]

print(solution(part1=True))
print(solution(part1=False))

