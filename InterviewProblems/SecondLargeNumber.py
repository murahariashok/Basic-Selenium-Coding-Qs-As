arr=[20,50,10,80,5,55,78,34,11,17]
sortNum = sorted(arr)
print(sortNum)
largNum = arr[0]
larg2Num = arr[0]

for i in arr:
    if largNum<i:
        larg2Num = largNum
        largNum = i
    elif largNum>i and larg2Num<i:
        larg2Num = i