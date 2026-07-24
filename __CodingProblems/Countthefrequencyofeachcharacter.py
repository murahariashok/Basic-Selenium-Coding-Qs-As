
#Count the frequency of each character

# word = "Programming"
word = "Python programming language"
dict = {}

for i in word.lower().replace(" ",""):
    if i in dict:
        dict[i]+=1
    else:
        dict[i] = 1

for k,v in dict.items():
    print(f"{k} : {v} ")