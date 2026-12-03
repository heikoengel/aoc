with open("data03", encoding="utf-8") as f:
    tmap = [l.strip() for l in f.readlines()]

rows = len(tmap)
cols = len(tmap[0])

# Part 1: all aligned squares

squares = 0
for row in range(rows):
    for col in range(cols):
        if tmap[row][col] != "#":
            continue  # no tree at current position
        srange = min(cols - col, rows - row)
        for step in range(1, srange):
            if tmap[row][col+step] == "#" and \
               tmap[row+step][col] == "#" and \
               tmap[row+step][col+step] == "#":
                squares += 1

print(squares)



# Part 2: add rotated squares

for row in range(rows):
    for col in range(cols):
        if tmap[row][col] != "#":
            continue  # no tree at current position

        # we are at the top-left corner now -> search for bottom-left
        # candidates at any location that is further right and further
        # down:
        for srow in range(row + 1, rows):
            for scol in range(col + 1, cols):
                if tmap[srow][scol] != "#":
                    continue  # no tree at current position
                a = srow - row
                b = scol - col
                if scol + a >= cols:
                    continue  # exceeds right border
                if row - b < 0:
                    continue  # exceeds top border
                if tmap[row - b][col + a] == "#" and \
                   tmap[row + a - b][col + b + a] == "#":
                    squares += 1

print(squares)
