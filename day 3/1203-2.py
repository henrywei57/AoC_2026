with open("day 3/input.txt", "r") as file:
    map = [list(line.strip()) for line in file if line.strip()]

# map = [
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#', '#', '#']
# ]

points = [(r, c) for r, row in enumerate(map) for c, ch in enumerate(row) if ch == "#"]
point_set = set(points)

count = 0
for a, (r1, c1) in enumerate(points):
    for r2, c2 in points[a + 1:]:
        dr, dc = r2 - r1, c2 - c1
        if (r2 + dc, c2 - dr) in point_set and (r1 + dc, c1 - dr) in point_set:
            count += 1

print(count // 2)


#i wasnt able to complete this myself :(