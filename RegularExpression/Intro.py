import re

text = "The rain in Spain"

#findall = al matching char return in list
x = re.findall("ai", text) #['ai', 'ai']
print(x)

x = re.findall("n", text)  #['n', 'n', 'n']
print(x)

#search()
x = re.search("i",text) #<re.Match object; span=(6, 7), match='i'>
print(x)

x = re.search("z",text)
print(x) #None

#split()

x = re.split(" ", text) #['The', 'rain', 'in', 'Spain']
print(x)

x = re.split("", text) #['', 'T', 'h', 'e', ' ', 'r', 'a', 'i', 'n', ' ', 'i', 'n', ' ', 'S', 'p', 'a', 'i', 'n', '']
print(x)

x = re.split("n" , text ,2)
print(x) #['The rai', ' i', ' Spain']

x = re.split("n" , text ,10)
print(x) #['The rai', ' i', ' Spai', '']


#sub()
x = re.sub("n","999",text)
print(x) #The rai999 i999 Spai999

x = re.sub("n","999",text,2)
print(x) #The rai999 i999 Spain


"""
.span() returns a tuple containing the start-, and end positions of the match. return positions like (3,6)
.string returns the string passed into the function
.group() returns the part of the string where there was a match
"""


'''
sdfsd;sdfsdf-;sdf;sdfs-
[^;-]+ return  [sdfsd , sdfsdf,sdfsdfs] expect ; - and + used to continue te word

'''