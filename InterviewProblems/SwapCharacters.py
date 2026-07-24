
word ="HexAwarE"
# print(word.swapcase())
swapCases =""
for i in word:
    if (i.isupper()):
        swapCases+=i.lower()
    else:
        swapCases+=i.upper()
print(swapCases)   #hEXaWARe
