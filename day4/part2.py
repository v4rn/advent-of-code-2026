import math

def is_equal(s1, s2):
    for i in range(len(s1)):
        if s1[i] != "?" and s2[i] != "?" and s1[i] != s2[i]:
            return False
    return True

def optimize(s):
    optimized_min = float("inf")

    end = len(s) // 2 + 1
    while end >= 3:
        ss = s[0:end]
        sslen = len(ss)
        repeat = math.ceil(len(s)/len(ss))

        test = repeat * ss
        if is_equal(test[:len(s)], s):
            optimized_min = min(sslen, optimized_min)

        end -= 1

    return optimized_min

with open("input.txt") as f:
    s = ""
    for line in f:
        s += line.strip("\n")
    
    print(optimize(s))
