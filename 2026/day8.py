import math

def solution(part1=True):
    with open("day8_input.txt", "r") as f:
        seed = f.readline()[6:-1]
        p_start = int(f.readline()[16:-1])
        p_end = int(f.readline()[17:-1])

    if part1:
        pw = seed
        step = 1
        while len(pw) < p_start + p_end:
            pw += pw[step-1:step*2-1][::-1]
            step += 1

        return pw[p_start-1:p_start+p_end-1]
    else:
        p_start += 100000000000000
        # Determine how many steps required to reach each
        # final password character and then move each
        # backward to the start to see where it lands
        pw_len = len(seed)
        req_len = p_start + p_end
        step = 0

        def lens(step):
            if step == 0:
                return 0
            else:
                return int(len(seed) + (step-1)*step/2)

        def closest_step(ind):
            return int(math.floor((-1 + math.sqrt(1 + (ind - len(seed))*8))/2))

        def rev_step(step, ind):
            while ind >= len(seed):
                step = closest_step(ind) + 1
                offset = ind - lens(step)
                ind = (step-1)*2 - offset
            return ind

        real_pw = ''
        for ind in range(p_start, p_start+p_end):
            real_pw += seed[rev_step(closest_step(ind-1), ind-1)]

        return real_pw

print(solution(part1=True))
print(solution(part1=False))

