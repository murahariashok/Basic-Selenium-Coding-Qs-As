
#4. Count Character Occurrence
s = "automation"
dict ={}

for i in s:
    if i in dict:
        dict[i]+=1
    else:
        dict[i]=1

print(dict) #{'a': 2, 'u': 1, 't': 2, 'o': 2, 'm': 1, 'i': 1, 'n': 1}
