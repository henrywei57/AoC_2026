from itertools import product

with open("day 5/input.txt", "r", encoding="utf-8") as file:
    content = file.read()
# contentArray = list(content.split(" "))
contentArray = content.split()
contentArray = [x[1:-1] for x in contentArray]
# contentArray = ["9", "*9", "/2", "1->9", "oct", "bksp"]
# print(contentArray)
# numList = [x for x in contentArray if len(x) == 1]
# print(numList)
# restContent = list(set(contentArray) - set(numList))
# print(restContent)
total = 0
found = {0}
k = 0
for p in product(contentArray, repeat=3):
    num = k
    print("k: "+str(k))
    print("k: "+str(p))
    for i in range(len(p)):
        print("i: "+p[i])
        if p[i].isdigit():
            num = int(str(num)+p[i])
        else:
            try:
                equation = str(num)+p[i].replace("/", "//")
                num = eval(equation)
            except SyntaxError:
                print("err")
                if("->" in p[i]):
                    print("".join(list(p[i])[1:3]))
                    print("->")
                    temp = list(map(int, str(num)))
                    print(temp)
                    old, new = p[i].split("->")
                    num = int(str(num).replace(old, new))
                    print(i)
                elif(p[i] == "oct"):
                    print("oct")
                    temp2 = list(oct(int(num)))[2:]
                    num = int("".join(map(str, temp2)))
                    if(not temp2):
                        temp2 = [0]
                elif(p[i] == "bksp"):
                    print("bksp")
                    temp3 = list(map(int, str(num)))[0:-1]
                    if(not temp3):
                        temp3 = [0]
                    print(temp3)
                    num = int("".join(map(str, temp3)))
                else:
                    raise ValueError("unknown button: " + repr(p[i]))
        found.add(num)
        print(num)
        print("-------------")
    print(num)
    print("===============")
print("/////////////////////////")
total = sum(found)
print(total)

# temp3 = []
# if(not temp3):
#     temp3 = [0]
# num = int("".join(map(str, temp3)))
# print(num)
print(contentArray)
