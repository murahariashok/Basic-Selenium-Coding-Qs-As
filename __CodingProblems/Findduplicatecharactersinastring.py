
word = "Python programming language"
dict ={}

for char in word.lower().replace(" ",""):
    if char in dict:
        dict[char]+=1
    else:
        dict[char] = 1

for k , v in dict.items():
    if v > 1:
        print(f"{k} : {v}")