with open("day 4/input.txt", "r") as file:
    map = list(file.read().replace("\n", ""))

totalCount = 0

# map = [
#     ['r', 'g', 'b', 'r', 'g', 'b', 'r', 'g', 'b', 'r'],
#     ['?', 'r', 'v'],
#     ['o', '?', '?', 'v', '?', '?', '?', 'y'],
#     ['?', '?', 'b', 'g', '?', 'v', '?', '?'],
#     ['?', '?', 'b', '?', '?', '?', '?'],
#     ['?', '?', '?']
# ]


for p in range(1, len(map) + 1):
    for x in range(p):
        if len(set(map[x::p]) - {"?"}) > 1:
            break
    else:
        totalCount += p
        break

print(totalCount)
                


# nums = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
# print(nums[::10])