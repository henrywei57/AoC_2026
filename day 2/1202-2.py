with open("day 2/input.txt", "r", encoding="utf-8") as file:
    content = file.read()
contentArray = list(content)

# contentArray = ["r","y","b","r","y","b"]

pattern = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}

intCnt = {"r":0,"v":0,"b":0,"g":0,"y":0,"o":0}

for i in contentArray:
    intCnt[i] += 1

print(intCnt)
intCnt = {k: v for k, v in intCnt.items() if v != 0}
print(intCnt)

newContent = ["r"]
for i in intCnt:
    for j in range(intCnt[i]):
        newContent.append(i)

print(newContent)





count = pattern[newContent[0]]
prev = pattern[newContent[0]]


print(pattern[newContent[0]])
print(prev)
print(count)
print("----------------")

for i in range(len(newContent)-1):
    curr = pattern[newContent[i+1]]

    if(curr<=prev):
        count += 6 - prev + curr   
        print(6 - prev + curr)
        print("curr<=prev") 
    else:
        count += curr - prev
        print(curr - prev)
        print("curr>prev") 
    print(curr)
    print(prev)
    print(count)
    print("----------------")
    prev = pattern[newContent[i+1]]

print(count)