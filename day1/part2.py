item_freq = {}
with open("input.txt") as f:
    for line in f:
        if line:
            item = int(line)
            item_freq.setdefault(item, 0)
            item_freq[item] += 1

import heapq
most_common = []
for item in item_freq:
    freq = -1 * item_freq[item]
    if len(most_common) < 3:
        heapq.heappush(most_common, (freq, item))
    elif freq > most_common[0][0]:
        heapq.heappushpop(most_common, (freq, item))

result = 1
for _, item in most_common:
    result *= item

print(result)

