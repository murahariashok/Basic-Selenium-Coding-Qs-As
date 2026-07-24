
def funct(*args):
    print(sum(args))

funct(2,3,4,5,67,1)



def funct1(**args):
    print(args)

funct1(name= "ashok",age =27)


#yeild

def func():
    yield 1
    yield 2
    yield 3
    yield 4

emp = func()
print(next(emp))

print(next(emp))


def fun():
    for i in range(1,9):
        yield  i

for i in fun():
    print(i)


#lambda

x = lambda a,b : a+b

print(x(12,12))

x1 = lambda x : x**x
print(x1(10))


#

list12 = [2,3,4,5,6]
list12.append(19)
print(list12)
list12.extend([11,23,4])
print(list12)

list12.insert(1,100)
print(list12)


try:
    print("hello")
except:
    print("hyyy")
else:
    print("ashok")
finally:
    print("bye bye")


# #contxt manager
# file = open("status_code_counts.txt","r")
# data = file.read()
# print(data)
# file.close()
#
# with open("status_code_counts.txt","r") as file:
#     data = file.read()
#     print(data)



#iteraroe

numbers = [10, 20, 30, 40]

n = iter(numbers)

print(next(n))

class math:

    @staticmethod
    def mul(a,b):
        print(a*b)

    @classmethod
    def add(cls,a,b):
        print(a+b)

m = math
m.mul(10,10)
m.add(10,10)



