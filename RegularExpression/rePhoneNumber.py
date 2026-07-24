import re

text =''' my name is ashok my number 9640284195 and alter
       native number is +91-8308585509  and (333)-333-7777
       '''
pattern = "\d{10}"
numbers = re.findall(pattern, text)
print(numbers)

#i need only
pattern = "\+91-\d{10}"
num = re.findall(pattern, text)
print(num)


pattern = "\(\d{3}\)-\d{3}-\d{4}| \d{10}"
x = re.findall(pattern,text)
print(x)