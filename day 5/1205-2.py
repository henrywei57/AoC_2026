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
queue = [0]
for k in queue:  # queue grows while we loop over it
    print("k: "+str(k))
    print("k: "+str(contentArray))
    for i, p in enumerate(contentArray):
        num = k
        print("i: "+p)
        if p.isdigit():
            num = int(str(num)+p)
        else:
            try:
                equation = str(num)+p.replace("/", "//")
                num = eval(equation)
            except SyntaxError:
                print("err")
                if("->" in p):
                    print("".join(list(p)[1:3]))
                    print("->")
                    temp = list(map(int, str(num)))
                    print(temp)
                    old, new = p.split("->")
                    num = int(str(num).replace(old, new))
                    print(i)
                elif(p == "oct"):
                    print("oct")
                    temp2 = list(oct(int(num)))[2:]
                    num = int("".join(map(str, temp2)))
                    if(not temp2):
                        temp2 = [0]
                elif(p == "bksp"):
                    print("bksp")
                    temp3 = list(map(int, str(num)))[0:-1]
                    if(not temp3):
                        temp3 = [0]
                    print(temp3)
                    num = int("".join(map(str, temp3)))
                else:
                    raise ValueError("unknown button: " + repr(p))
        if num > 9999:  # screen only fits four digits, so the button does nothing
            num = k
        if num not in found:
            found.add(num)
            queue.append(num)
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