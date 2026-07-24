
#Remove duplicate characters

word = "Programming" #sequence of return characters
set_str = ""

for i in word:
    if i not in set_str:
        set_str = set_str+i
print(set_str)


word = "Programming"  #sequence of return characters
set_str1 = set()
for i in word:
    set_str1.add(i)

print("".join(set_str1))
