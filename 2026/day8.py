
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
        lens = [0, pw_len]
        while pw_len < req_len:
            step += 1
            pw_len += step
            lens.append(pw_len)

        def rev_step(step, ind):
            while step > 0:
                while ind <= lens[step] - 1:
                    step -= 1
                    if step == 0:
                        return ind
                offset = ind - lens[step]
                ind = (step-1)*2 - offset
                ind = flip_offset
            return ind

        real_pw = ''
        for ind in range(p_start, p_start+p_end):
            real_pw += seed[rev_step(step, ind-1)]

        return real_pw

print(solution(part1=True))
print(solution(part1=False))

