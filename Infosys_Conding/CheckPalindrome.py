
word = pla ="abcdcba"
rev_word = ""
for i in word:
    rev_word = i+rev_word

if pla == rev_word:
    print(f"Yeah {rev_word} is palindrome")
else:
    print(f"no {rev_word} isnot palindrome")

number= pal_num = 1234321

rev_num = 0

while number>0:
    rem = number%10
    rev_num = rev_num*10 + rem
    number//=10

if(rev_num == pal_num):
    print(f"Yeah {rev_num} is palindrome")
else:
    print(f"No {rev_num} is not palindrome")