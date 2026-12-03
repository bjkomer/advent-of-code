
def solution(part1=True):
    with open("day3_input.txt", "r") as f:
        arr = f.readlines()
        width = len(arr[0]) - 1
        height = len(arr)

    count = 0
    if part1:
        for i in range(width):
            for j in range(height):
                if arr[j][i] == "#":
                    for k in range(1, min(height - j, width - i)):
                        if arr[j+k][i+k] == "#" and arr[j+k][i] == "#" and arr[j][i+k] == "#":
                            count += 1
    else:
        # Square can be fully defined from any two ordered points
        # Brute force iterate every pair, and calculate if the other two corners exist
        for ind1 in range(width*height):
            i1 = ind1 % width
            j1 = ind1 // height
            if arr[j1][i1] == "#":
                for ind2 in range(ind1+1, width*height):
                    i2 = ind2 % width
                    j2 = ind2 // height
                    if arr[j2][i2] == "#":
                        # Use the displacement to find the other two corners
                        dw = i2-i1
                        dh = j2-j1
                        i3 = i2 - dh
                        j3 = j2 + dw
                        ind3 = j3*width + i3
                        i4 = i1 - dh
                        j4 = j1 + dw
                        ind4 = j4*width + i4
                        # Check that the points are new
                        if ind3 > ind1 and ind4 > ind1:
                            if 0 <= i3 < width and 0 <= i4 < width and 0 <= j3 < height and 0 <= j4 < height:
                                if arr[j3][i3] == "#" and arr[j4][i4] == "#":
                                    count += 1
    return count


print(solution(part1=True))
print(solution(part1=False))
