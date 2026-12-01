from collections import Counter
from math import prod

with open("data01", encoding="utf-8") as f:
    data = [int(x) for x in f.readlines()]

cnt = Counter(data)

# part 1
print(prod(x[0] for x in cnt.most_common(3)))

# part 2
print(prod(x[0] for x in cnt.most_common()[-3:]))
