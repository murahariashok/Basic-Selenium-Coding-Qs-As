


#9. check the Prime Number  and print  prime numbers

# n = 79   #79 is a prime number
# n = 78  #78 is not a prime number
# n = 77  #78 is  a prime number
# flag = True
# for i in range(2,n):
#     if n%2 == 0:
#         flag = False
#         break
# if flag:
#     print(f'{n} is a prime number')
# else:
#     print(f'{n} is not a prime number')


#print prime numbers

for i in range(2,79):
    flag = True
    for j in range(2,i):  #2 3 5 7 11 13 17 19 23 29 31 37 41 43 47 53 59 61 67 71 73 
        if i%j == 0:
            flag = False
            break
    if flag:
        print(i, end=" ")
