
word ="abcdcba"
word_rev = word
rev_palindrome =""

for i in word:
    rev_palindrome = i+rev_palindrome

if  word_rev == rev_palindrome:
    print(f"{word_rev} is palindrome")
else:
    print(f"{word_rev} is not palindrome")