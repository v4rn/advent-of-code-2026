import math
from itertools import product

def find_shortest_inst(s):
    i = 0
    for j in range(1, len(s)):
        ss = s[i:j]
        test = math.ceil(len(s)/len(ss)) * ss
        # print(ss, test, s)
        if test[:len(s)] == s:
            return ss
    return s

def compute(s):
    if "?" not in s:
        return len(find_shortest_inst(s))

    choices = [ch for ch in set(s) if ch != "?"]
    if not choices:
        return 1

    missing_pos = [i for i in range(len(s)) if s[i] == "?"]
    permutations = ["".join(p) for p in product(choices, repeat=len(missing_pos))]

    min_len = float("inf")
    for perm in permutations:
        sl = list(s)
        for perm_ch, insert_pos in zip(perm, missing_pos):
            sl[insert_pos] = perm_ch
        match = find_shortest_inst("".join(sl))
        min_len = min(min_len, len(match))
    return min_len

with open("input.txt") as f:
    res = 0
    for line in f:
        s = line.strip("\n")
        res += compute(s)
    print(res)
