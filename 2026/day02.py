from collections import Counter

SEQ = "roygbv"

with open("data02", encoding="utf-8") as f:
    instructions = list(f.read().strip())


# Part 1

def color2dist(cur, target):
    """get distance between target color and the current color"""
    if cur == target:
        return len(SEQ)
    distance = 1
    pos = SEQ.index(cur)
    for _ in range(len(SEQ)):
        if SEQ[(pos + distance) % len(SEQ)] == target:
            return distance
        distance += 1
    raise ValueError("invalid color target, not found in SEQ")


col = "r"  # start at color 'r'
total_dist = 0
for instr in instructions:
    total_dist += abs(color2dist(col, instr))
    col = instr

print(total_dist)


# Part 2

def dist2color(cur, distance):
    """get color of a specific distance from the current color"""
    if distance == len(SEQ):
        return cur
    return SEQ[(SEQ.index(cur) + distance) % len(SEQ)]


col = "r"  # start at color 'r'
total_dist = len(SEQ)  # step to first r is max distance
cnt = Counter(instructions)

while cnt[col] > 0:
    total_dist += (cnt[col] - 1) * len(SEQ)
    cnt[col] = 0  # all waypoints of this color used
    for dist in range(len(SEQ)-1, 0, -1):
        next_col = dist2color(col, dist)
        if next_col in cnt.keys() and cnt[next_col] > 0:
            total_dist += dist
            col = next_col
            break

print(total_dist)
