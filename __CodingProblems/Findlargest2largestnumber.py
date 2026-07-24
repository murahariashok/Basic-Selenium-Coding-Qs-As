
#Find the largest and second largest number

numbers = [10, 45, 78, 23, 90, 67, 99, 34, 68]


largest =  numbers[0]
second_larg = numbers[0]

largest = second_larg = numbers[0]

for i in numbers:
    if i>largest:
        second_larg = largest
        largest = i
    elif largest > i and i > second_larg:
        second_larg  = i

print(f"largest number is :  {largest}")
print(f"second largest number is : {second_larg}")


#smallest and second smallest numbers

smallest = numbers[0]
second_small = numbers[1]

for i in numbers:
    if i < smallest:
        second_small = smallest
        smallest = i
    elif smallest< i <second_small:
        second_small = i
print(f"smallest number is :  {smallest}")
print(f"second smallest number is : {second_small}")