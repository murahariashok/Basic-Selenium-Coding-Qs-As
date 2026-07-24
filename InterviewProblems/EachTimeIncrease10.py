

num = 58697  #[50000,8000,600,90,7]
place = 1
list =[]
while num>0 :
    rem = num%10
    list.append(rem*place)
    place*=10
    num//=10
print(list)