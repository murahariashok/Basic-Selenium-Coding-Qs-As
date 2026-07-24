
#Reverse each word in a sentence

words = "This is Ashok Murahari"
rev_words =""
split_word = words.split(" ")
for i in split_word:
    rev =""
    for char in i:
        rev = char+ rev
    rev_words = rev_words+ rev+ " "
print(rev_words)

words = "Python is a programming language"

rev_word =""
for i in words.split(" "):
    rev = ""
    for char in i:
        rev = char + rev
    rev_word += rev + " "
print(rev_word)

