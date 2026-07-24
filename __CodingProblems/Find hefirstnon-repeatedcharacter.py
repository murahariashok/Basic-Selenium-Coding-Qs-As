#Find the first non-repeated character

text = "programming"
dict = {}

for i in text:
    if i in dict:
        dict[i] +=1
    else:
        dict[i] = 1

for char in dict:
    if dict[char] == 1 :
        print(f" first non repeated characters is {char}")
        break

#sing count

text = "programming"

for i in text:
    if text.count(i) == 1:
        print(f" first non repeated characters is {char}")
        break
