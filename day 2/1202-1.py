with open("day 2/input.txt", "r", encoding="utf-8") as file:
    content = file.read()
contentArray = list(content)

# contentArray = ["o","b","b","v","b"]

pattern = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}


# print(contentArray)

count = pattern[contentArray[0]]
prev = pattern[contentArray[0]]



for i in range(len(contentArray)-1):
    curr = pattern[contentArray[i+1]]

    print(curr)
    print(prev)
    print(count)
    print("----------------")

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
    prev = pattern[contentArray[i+1]]

print(count)