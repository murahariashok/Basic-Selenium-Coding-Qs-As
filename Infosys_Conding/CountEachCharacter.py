
#Count occurrences of each character
word ="Python Programming"

com_word = word.replace ( " ","").lower()

dict ={}
for char in com_word:
    if char in dict:
        dict[char]+=1
    else:
        dict[char] = 1

print(dict.items())

#duplicatae characters

for i in dict:
    if dict[i]>1 :
        print(i,"  :  ",dict[i]) #all dupicates

for i in dict:
    if dict[i] ==1 :
        print(i ," :  ", dict[i]) #y 
        break