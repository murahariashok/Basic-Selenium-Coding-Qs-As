


# number = 28
# flag = True
#
# for i in range(2,number):
#     if(number%2 == 0):
#         flag = False
#         break
# if flag:
#     print(f"{number} is prime number")
# else:
#     print(f"{number} is not a prime number")


#print prime number

numbers = 50
for i in range(2,numbers):
    flag = True
    for j in range(2,i):
        if i%j ==  0:
            flag = False
            break
    if flag:
        print(i)