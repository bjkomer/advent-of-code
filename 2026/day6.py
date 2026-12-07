from collections import defaultdict, deque
import numpy as np

def solution(part1=True):
    conn = defaultdict(lambda: [])
    with open("day6_input.txt", "r") as f:
        for l in f.readlines():
            i, lst = l[:-1].split("-")
            lst = lst.split(",")
            conn[i].extend(lst)
            for j in lst:
                conn[j].append(i)
    if part1:
        # It makes a perfect fully connected square
        # So the element with the furthest distance
        # from any edge (node with only 3 connections)
        # is the center
        checked = set()
        to_check = deque()
        for k, v in conn.items():
            if len(v) == 2:
                to_check.append(k)
                checked.add(k)

        while len(to_check) > 0:
            next_check = to_check.popleft()
            for c in conn[next_check]:
                if c not in checked:
                    checked.add(c)
                    to_check.append(c)

        return next_check
    else:
        # Define initial coordinates of all lights
        # using a random corner as (0, 0)
        # can determine true perimeter coordinates using this
        # next inner corner is also known, continue process
        # to the center. Determine coordinate transform matrix
        # from ID 1,2,3 and then apply it to ID 2026
        # Can also use shortest distance to the vertical and
        # horizontal edge from each relevant ID to get its
        # coordinate, rather than compute all coordinates
        
        coord = {}
        for k, v in conn.items():
            if len(v) == 2:
                initial_corner = k
                coord[k] = (0, 0)
                break
        h_edges = [initial_corner, conn[k][0]]
        coord[h_edges[1]] = (0, 1)
        v_edges = [initial_corner, conn[k][1]]
        coord[v_edges[1]] = (1, 0)
        checked = set([initial_corner, h_edges[1], v_edges[1]])

        cur_check = h_edges[1]
        while len(conn[cur_check]) > 2:
            for c in conn[cur_check]:
                if c not in checked and len(conn[c]) < 4:
                    coord[c] = (0, len(h_edges))
                    h_edges.append(c)
                    checked.add(c)
                    cur_check = c
                    break
            else:
                raise ValueError
        
        cur_check = v_edges[1]
        while len(conn[cur_check]) > 2:
            for c in conn[cur_check]:
                if c not in checked and len(conn[c]) < 4:
                    coord[c] = (len(v_edges), 0)
                    v_edges.append(c)
                    checked.add(c)
                    cur_check = c
                    break
            else:
                raise ValueError

        def min_dist(coord, edge):
            to_expand = deque([(coord, 0)])
            checked = set([coord])

            while len(to_expand) > 0:
                next_check, cost = to_expand.popleft()
                print(next_check)
                print(edge)
                if next_check in edge:
                    return cost
                for c in conn[next_check]:
                    if c not in checked:
                        checked.add(c)
                        to_expand.append((c, cost + 1))
            raise ValueError

        new_coord = {}
        new_coord['1'] = (47, 30)
        new_coord['2'] = (29, 59)
        new_coord['3'] = (56, 35)
        goal = '2026'
        #new_coord['1'] = (11, 20)
        #new_coord['2'] = (10, 22)
        #new_coord['3'] = (12, 20)
        #goal = '7'
        for ind in ['1', '2', '3', goal]:
           coord[ind] = (min_dist(ind, h_edges), min_dist(ind, v_edges))

        mat = np.linalg.solve(
            np.array(
                [
                    [coord['1'][0], coord['2'][0], coord['3'][0]],
                    [coord['1'][1], coord['2'][1], coord['3'][1]],
                    [1, 1, 1],
                ]
            ).T,
            np.array(
                [
                    [new_coord['1'][0], new_coord['2'][0], new_coord['3'][0]],
                    [new_coord['1'][1], new_coord['2'][1], new_coord['3'][1]],
                    [1, 1, 1],
                ]
            ).T,
        ).T

        new_coord[goal] = (
            mat[0][0]*coord[goal][0] + mat[0][1]*coord[goal][1] + mat[0][2],
            mat[1][0]*coord[goal][1] + mat[1][1]*coord[goal][1] + mat[1][2]
        )
        return new_coord[goal]

print(solution(part1=True))
print(solution(part1=False))

