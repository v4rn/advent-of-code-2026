m = []

with open("input.txt") as f:
    for line in f:
        m.append(list(line.strip("\n")))

R, C = len(m), len(m[0])
minRC = min(R, C)

points = set()
for r in range(R):
    for c in range(C):
        if m[r][c] == "#":
            points.add((r,c))

count = 0
for r in range(R):
    for c in range(C):
        if (r, c) in points:
            for dx in range(1, minRC):
                candidates = [(r, c+dx), (r+dx,c+dx), (r+dx,c)]
                if all([pt in points for pt in candidates]):
                    count += 1
        for off in range(1, C-1):
            offc = c + off
            if (r, offc) in points:
                for dx in range(1, minRC):
                    if off < dx:
                        candidates = [(r+off, c+dx), (r+dx,c+dx-off), (r+dx-off,c)]
                        if all([pt in points for pt in candidates]):
                            count += 1

print(count)
