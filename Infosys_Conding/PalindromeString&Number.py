
s = pal = "madam"

rev = ""
for i in s:
    rev = i+rev

if pal == rev:
    print("Is palindrome")
else:
    print("Is palindrome")

num = rev = 1234321

rev_num = 0

while num > 0:
    rem = num %10
    rev_num = rev_num*10+rem
    num//=10

if rev_num == rev:
    print("Is palindrome")
else:
    print("Is palindrome")