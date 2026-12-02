with open("day 1/input.txt", "r", encoding="utf-8") as file:
    content = file.read()
contentArray = content.split("\n")
noNullContentArray = [int(x) for x in contentArray if x.strip() != ""]


# print(noNullContentArray)

counterArray = {}
for i in noNullContentArray:
    counterArray[i] = 0



for i in noNullContentArray:
    counterArray[i] += 1

# print(counterArray)

# print(counterArray.index(sorted(counterArray)[0]))
# print(str(counterArray).split(", "))



# intCounter = [int(x) for x in counterArray]

sortedInt = dict(sorted(counterArray.items(), key=lambda item: item[1], reverse=True))

# print(dict(list(sortedInt.items())[0:3]))



asodsodaosjd = list(dict(list(sortedInt.items())[0:3]).keys())
print(asodsodaosjd[0]*asodsodaosjd[1]*asodsodaosjd[2])


# print(sortedInt[0:3])

# topThree = sortedInt[0:3]
# print(topThree)


# print(intCounter)
# print(reversed(intCounter))
