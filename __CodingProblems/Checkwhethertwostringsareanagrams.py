
#Check whether two strings are anagrams

str1 = "listen"
str2 = "silent"

if sorted(str1) == sorted(str2):
    print("anagrams")
else:
    print("not anagrams")

str1 = "Dormitory"
str2 = "Dirty Room"

if sorted(str1.lower().replace(" ","")) == sorted(str2.lower().replace(" ","")):
    print("anagrams")
else:
    print("not anagrams")

