# word = "Programming" #reverse_word = gnimmargorP

word = "Programming"

rev_word = ""

for i in word:
    rev_word = i + rev_word
print(rev_word)


# words = "Python Automation Test Enginner" #nohtyP noitamotuA tseT rennignE
words = "Python Automation Test Enginner"

rev_words = ""
for word in words.split(" "):
    rev_wordF = ""
    for i in word:
        rev_wordF = i+rev_wordF
    rev_words = rev_words+ rev_wordF + " "
print(rev_words)

#number = 1234321
number = 1234321
rev_num = 0
while (number> 0 ):
    rem = number %10
    rev_num =  rev_num*10+rem
    number//=10
print(rev_num)