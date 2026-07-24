
#14. Count and print Vowels
s="Automation"
count = 0
list = []

for i in s.lower():
    if i  in "aeiou":
        count+=1
        list.append(i)

print(count)
print(list)
