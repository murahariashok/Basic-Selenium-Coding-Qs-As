
number =123454321
num = number
num_rev =0

while num > 0:
    rem = num % 10
    num_rev = num_rev*10 + rem
    num//=10

if num == num_rev:
    print(f"{num_rev } is palindrome")
else:
    print(f"{num_rev} is not palindrome")
