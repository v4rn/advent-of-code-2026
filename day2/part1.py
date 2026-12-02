input_ = None
with open("input.txt") as f:
    input_ = f.readline().strip("\n")

interim = [
  [6, 1, 2, 3, 4, 5],
  [5, 6, 1, 2, 3, 4],
  [4, 5, 6, 1, 2, 3],
  [3, 4, 5, 6, 1, 2],
  [2, 3, 4, 5, 6, 1],
  [1, 2, 3, 4, 5, 6],
]

map = {}
for pi, pc in enumerate("roygbv"):
    for ni, nc in enumerate("roygbv"):
        map[pc, nc] = interim[pi][ni]

distance = 0
prev = 'r'
for next in input_:
    distance += map[prev, next]
    prev = next

print(distance)
