import math

class Barcode:

    def __init__(self, chars):
        self.chars = chars

    def split(self, size):
        s = []
        for i in range(0, len(self.chars), size):
            s.append(Barcode(self.chars[i:i+size]))
        return s

    def __len__(self):
        return len(self.chars)

    def __eq__(self, other):
        if not isinstance(other, Barcode):
            return NotImplementedError

        for i in range(min(len(self.chars), len(other))):
            if self.chars[i] != other.chars[i] and self.chars[i] != "?" and other.chars[i] != "?":
                return False
        return True


def load(part1=True):
    barcodes = []
    with open("day4_input.txt", "r") as f:
        if part1:
            for l in f.readlines():
                barcodes.append(Barcode(l[:-1]))
        else:
            for l in f.readlines():
                barcodes.append(l[:-1])
            barcodes = [Barcode("".join(barcodes))]
    return barcodes

def min_instruction(barcode):
    # Start from low to high and try instructions until they work
    # Transform the barcode into rectanges of various lengths
    # and check that the columns are all equal
    for k in range(1, len(barcode)+1):
        splits = barcode.split(k)
        # Standard equality assumptions don't apply with "?" involved
        # Need to check every split with every other split to be sure
        # Can't simply use:
        # if all(s == splits[0] for s in splits):
        #     return k
        for i in range(len(splits)):
            for j in range(i+1, len(splits)):
                if splits[i] != splits[j]:
                    break
            else:
                continue
            break
        else:
            return k
    return len(barcode)

def solution(part1=True):
    barcodes = load(part1)
    count = 0
    for b in barcodes:
        print(min_instruction(b))
        count += min_instruction(b)
    return count


print(solution(part1=True))
print(solution(part1=False))
