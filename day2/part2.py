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

prgm_freq = {}
for ch in input_:
    prgm_freq.setdefault(ch, 0)
    prgm_freq[ch] += 1

newinput = ""
prev_ch = 'r'

while prgm_freq:
    max_distance = 0
    next_ch = None

    for ch in prgm_freq:
        distance = map[prev_ch, ch]
        if distance > max_distance:
            next_ch = ch
            max_distance = distance

    assert next_ch is not None
    assert max_distance != 0

    newinput += prgm_freq.pop(next_ch) * next_ch
    prev_ch = next_ch

distance = 0
prev = 'r'
for next in newinput:
    distance += map[prev, next]
    prev = next

print(distance)
