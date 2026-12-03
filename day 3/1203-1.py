with open("day 3/input.txt", "r") as file:
    map = [list(line.strip()) for line in file if line.strip()]

# map = [
#     ['#', '.', '#', '.', '#'],
#     ['.', '.', '.', '.', '.'],
#     ['#', '.', '#', '.', '#'],
#     ['.', '.', '.', '.', '.'],
#     ['#', '.', '#', '.', '#']
# ]


# map = [
#     ['#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#'],
#     ['#', '#', '#', '#', '#']
# ]


# map = [
#     ['#', '.', '.', '.', '#', '.', '.'],
#     ['.', '.', '.', '.', '.', '.', '.'],
#     ['.', '.', '#', '.', '.', '.', '#'],
#     ['.', '.', '.', '.', '.', '.', '.'],
#     ['#', '.', '.', '.', '#', '.', '.'],
#     ['.', '.', '.', '.', '.', '.', '.'],
#     ['.', '.', '#', '.', '.', '.', '#']
# ]


# print(map)
count = 0
hascount = 0
for i in range(len(map)):
    for j in range(len(map[i])-1):
        if map[i][j] == "#":
            hascount += 1
            k = j+1
            while k < (len(map[i])):
                if map[i][k] == "#":
                    print("i: "+str(i))
                    print("j: "+str(j))
                    print("k: "+str(k))

  
                    if(i+(k-j)<=len(map)-1):
                        if(map[i+(k-j)][j] == "#" and map[i+(k-j)][k] == "#"):
                            count += 1
                        print("count: "+str(count))
                    print("----------------------")
                k+=1

print(count)
print(hascount)
