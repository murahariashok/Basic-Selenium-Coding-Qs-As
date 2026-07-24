

#3. Find Duplicate Characters
s = "programming"
list = []

for i in s:
    if s.count(i)>1 and i not in list:
        list.append(i)

print(list)