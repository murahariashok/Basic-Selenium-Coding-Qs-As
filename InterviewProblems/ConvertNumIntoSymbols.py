
number= 658488
num = str(number)
Symbals =""

for i in range(len(num) - 1):
    if (int(num[i]) < int(num[i + 1])):
        Symbals += "<"
    elif (int(num[i]) > int(num[i + 1])):
        Symbals += ">"
    else:
        Symbals += "="

print(Symbals)


