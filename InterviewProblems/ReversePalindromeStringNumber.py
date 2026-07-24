# Online Python compiler (interpreter) to run Python online.
# Write Python 3 code in this online editor and run it.


word = words = "abcdcba"
number = num = 12321

rev_word = ""
rev_num = 0

for i in word:
    rev_word = i + rev_word

if words == rev_word:
    print("Is palindrome")
else:
    print("Is not palindrome")

while number > 0:
    rem = number % 10
    rev_num = rev_num * 10 + rem
    number //= 10

if num == rev_num:
    print("Is palindrome")
else:
    print("Is not palindrome")





