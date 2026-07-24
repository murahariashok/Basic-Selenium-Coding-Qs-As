
word = "Programming"
lst = []
for i in word.lower():
    if i in "aeiou":
        lst.append(i)
print(lst)


text = "Python Programming"
count_vowels = 0
lst_vowels = []
consonants = 0
for i in text.lower().replace(" ",""):
    if i in "aeiou":
        count_vowels +=1
        lst_vowels.append(i)
    else:
        consonants +=1

print(f" count if {count_vowels} and list of {lst_vowels}")
print(f"consonants is {consonants}")


#
text = "Python Programming"
vowels_count = sum(1 for i in text if i in "aeiou")
vowels_consonants = sum( 1 for i in text.lower().replace(" ","") if i not in "aeiou")
print(f"vowels count {vowels_count} and consonants {vowels_consonants}")
