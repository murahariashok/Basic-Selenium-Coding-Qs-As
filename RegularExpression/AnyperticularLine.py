import re

text = '''Note 1 - Ashok
dsjfndugutugrtgkklkoferkopfkfr
Note 2 - Venky 
dofjoirjfoierjiojfioer

Note 3 - baji 
sdfiojiofjoier
'''

pattern = "Note \d - [a-zA-Z]+[^ ]"
words = re.findall(pattern, text)
print(words) #['Note 1 - Ashok\n', 'Note 2 - Venky', 'Note 3 - baji']