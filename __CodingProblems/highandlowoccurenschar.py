#Write a python program to determine the most frequently occurring character and
# the least frequently occurring character in a given string

text = "automationtesting"
dict ={}

for char in text:
    if char in dict:
        dict[char]+=1
    else:
        dict[char] =1

max = 0
max_char = ""
min = len(text)
min_char = ""
for i in dict:
    if dict[i]>max:
        max = dict[i]
        max_char = i
    else:
        if dict[i]<min:
            min = dict[i]
            min_char = i

print(max_char, max)
print(min_char, min)
