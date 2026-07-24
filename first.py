# def factorial_function(n):
#     if n < 0:
#         return None
#     if n < 2:
#         return 1
#
#     product = 1
#     for i in range(2, n + 1):
#         product *= i
#     return product
#
#
# for n in range(1, 6):  # testing
#     print(n, factorial_function(n))


# def factorial_function(n):
#     if n<0:
#         return None
#     if n<2:
#         return 1
#     product = 1
#
#     for i in range(2,n+1):
#         product*=i
#     return product
#
# for i in range(1,100):
#     print(factorial_function(i))


# def fib(n):
#     if n < 1:
#         return None
#     if n < 3:
#         return 1
#
#     elem_1 = elem_2 = 1
#     the_sum = 0
#     for i in range(3, n + 1):
#         the_sum = elem_1 + elem_2
#         elem_1, elem_2 = elem_2, the_sum
#     return the_sum
#
#
# for n in range(1, 10):  # testing
#     print(n, "->", fib(n))


def f(n):
    if n<1:
        return None
    if n<3:
        return 1

    el1 =el2 =1
    sum =0

    for i in range(3,n+1):
        sum = el1+el2
        el1,el2 =el2,sum

    return sum

for i in range(1,10):
    print(f(i))


