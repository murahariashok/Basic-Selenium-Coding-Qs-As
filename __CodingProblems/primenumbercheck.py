# num = 29
# flag = True
# for i in range(2,num):
#     if num%i == 0:
#         print("not a prinme")
#         flag = False
#         break
# if flag:
#     print("prime number")


for i in range(2,20):
    flag1 = True
    for j in range(2,i):
        if i%j ==0:
            flag1 = False
            break
    if flag1:
        print(i)


