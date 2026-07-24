import re
from  functools import reduce
# text = "Python Automation"
#
# print(re.search("Automation", text))
#
# print(re.match("Automation", text))
# print(re.match("Python", text))
#
# print(re.findall("o",text))
#
# print(re.sub("o","555", text))
#
# print(re.split("o",text))
#
# text = "Order ID: 12345" # retyrn id
# print(re.findall("\d+",text))

email = "My email is test@example.com and test123@example.com  and test2aa@example.com"
pattern = r"[^\s][\w\d]+\@[\w]{7}\.[\w]{3}"
pat =re.findall(pattern,email)
print(pat)

text = "Call me at 9876543210"

print(re.findall("\d{10}",text))
print(re.search("9876543210",text))

text = "Order Number: ORD123456"

print(re.findall("ORD[\d]+", text))


num = [1,2,3,4,5]

aa = map((lambda x : x*2),num)
print(list(aa))

numbers = [1,2,3,4,5,6,7,8]
aa1 = filter(lambda x : x%2==0, numbers)
print(list(aa1))

numbers = [1,2,3,4,5,6,7,8]
aa2 = reduce(lambda a,b : a+b , numbers)
print(aa2)