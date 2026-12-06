
def apply(num, b):
    if b == "[oct]":
        num = str(oct(int(num)))[2:]
    elif b == "[bksp]":
        num = num[:-1]
        if len(num) == 0:
            num = "0"
    elif b[1] == "*":
        num = str(int(num) * int(b[2]))
    elif b[1] == "/":
        num = str(int(num) // int(b[2]))
    elif len(b) == 3:
        if num == "0":
            num = b[1]
        else:
            num += b[1]
    elif b[2:4] == "->":
        num = num.replace(b[1], b[4])
    else:
        raise NotImplementedError(b)
    return num


def solution(part1=True):
    with open("day5_input.txt", "r") as f:
        buttons_str = f.read()[:-1].split(" ")
    nums = set(["0"])
    if part1:
        # Try all combinations of 3 button presses
        for b1 in buttons_str:
            for b2 in buttons_str:
                for b3 in buttons_str:
                    nums.add(
                        int(apply(apply(apply("0", b1), b2), b3))
                    )
    else:
        # try all combinations from every number the first time it is reached
        to_expand = ["0"]
        while len(to_expand) > 0:
            next_check = to_expand.pop()
            for b in buttons_str:
                new_num = apply(next_check, b)
                if len(new_num) <= 4 and new_num not in nums:
                    nums.add(new_num)
                    to_expand.append(new_num)
    count = 0
    for n in nums:
        count += int(n)
    return count

print(solution(part1=True))
print(solution(part1=False))

