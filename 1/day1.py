from collections import Counter

ids = list(map(int, open("input.txt").readlines()))

total = 1
for n in Counter(ids).most_common(3):
    total *= n[0]

print(total)
