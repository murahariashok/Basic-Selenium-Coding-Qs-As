# Reverse the word

# word = "Programming"

# rev_word =""
# for i in word:
#     rev_word = i+rev_word

# print(rev_word)
# print(word[::-1])

# Rev=verse each word

# words="Python Porgramming Language"
# rev_tword =""

# for i in words.split(" "):
#     rev_word =""
#     for char in i:
#         rev_word = char+rev_word
#     rev_tword+=rev_word+" "
# print(rev_tword)

# rev_word =""
# for i in words.split(" "):
#     rev_word+= i[::-1]+" "
# print(rev_word)


# each occurence characters
# words="Python Porgramming Language"

# dict ={}

# for i in words.replace(" ","").lower():
#     if i in dict:
#         dict[i]+=1
#     else:
#         dict[i]=1

# #print each occernec
# print(dict)

# #print repeated characters

# for i in dict:
#     if dict[i]>1:
#         print(i ," : ", dict[i])

# #first non reapted character

# for i in dict:
#     if dict[i] == 1:
#         print(i)
#         break


# print max min and 2n max and 2nd min

# numbers = [10, 45, 78, 23, 90, 67, 99, 34, 68]
# maxi_num = numbers[0]
# maxi2_num = numbers[0]

# for num in numbers:
#     if num> maxi_num:
#         maxi2_num = maxi_num
#         maxi_num = num
#     elif maxi_num >num and maxi2_num<num:
#         maxi2_num = num
# print(maxi_num)
# print(maxi2_num)

# min_num = numbers[0]
# min2_num = numbers[1]

# for i in numbers:
#     if i< min_num:
#         min2_num =min_num
#         min_num = i
#     elif min_num<i and min2_num>i:
#         min2_num = i
# print(min_num)
# print(min2_num)


# check the prime number

# num = 29
# num = 28
# flag = True
# for i in range(2,num):
#     if num%2 == 0:
#         flag = False
#         break
# if flag:
#     print(num, "is prime number")
# else:
#     print(num, "is not a prime number")

# #print below 50 prime nubers

# for i in range(2,50):
#     flag = True
#     for j in range(2,i):
#         if i%j ==0:
#             flag = False
#             break

#     if flag:
#       print(i , end="  ")

# palindrom the string and number
# word = pal_word ="abcdcba"

# rev_word = ""

# for i in word:
#     rev_word = i+rev_word

# if pal_word == rev_word:
#     print(rev_word, " is palindrome")
# else:
#     print(rev_word," is not a palindrome")

# number=num =int("12321")
# rev_num = 0

# while number>0:
#     rem = number%10
#     rev_num = rev_num*10+rem
#     number//=10

# if num == rev_num:
#     print(rev_num, " is palindrome")
# else:
#     print(rev_num," is not a palindrome")

# Check whether two strings are anagrams

# str1 = "listen"
# str2 = "silent"

# if sorted(str1) == sorted(str2):
#     print("Anagrams")
# else:
#     print("not a Anagrams")

# str1 = "Dormitory"
# str2 = "Dirty Room"

# if sorted(str1.lower()) == sorted(str2.lower().replace(" ","")):
#     print("Anagrams")
# else:
#     print("not a Anagrams")


# print the vowels
# word = "Programming"

# list1 = []
# count =0
# for i in word.lower():
#     if i in "aeiou":
#         count+=1
#         list1.append(i)

# print(list1)
# print("count of vowels", count)


# text = "Python Programming"
# list_vowels=[]
# list_novowels =[]
# count_vowels =0
# count_notvowels = 0
# for i in text.lower().replace(" ",""):
#     if i in "aeiou":
#         count_vowels+=1
#         list_vowels.append(i)
#     else:
#         count_notvowels+=1
#         list_novowels.append(i)

# print(count_notvowels)
# print(list_novowels)
# print(count_vowels)
# print(list_vowels)

# word = "Programming"

# for i in word:
#     if i in "aeiouAEIOU":
#         word = word.replace(i, ")0")

# print(word)


# find the duplicates
# numbers = [10, 20, 30, 20, 40, 10, 50, 30]

# dup_num =[]

# for i in numbers:
#     if numbers.count(i) and i not in dup_num:
#         dup_num.append(i)

# print(dup_num) #all unique numbers

# numbers = [10, 20, 30, 20, 40, 10, 50, 30,60,60]
# dup_num1 =[]
# for i in numbers:
#     if numbers.count(i)>1 and i not in dup_num1 :
#         dup_num1.append(i)
# print(dup_num1)

# numbers = [10, 20, 30, 20, 40, 10, 50, 30,60,60]
# dup_not =[]
# for i in numbers:
#     if numbers.count(i) ==1 and i not in dup_not:
#         dup_not.append(i)
# print(dup_not)

# word ="programming"
# list_word =[]
# for i in word:
#     if word.count(i)>1 and i not in list_word:
#         list_word.append(i)
# print(list_word)

# find sum of targets
# list_num = (6, 8, 11, 6, 7, 18)
# target = 15

# for i in range(len(list_num)):
#     for j in range(i+1,len(list_num)):
#         if list_num[i]+list_num[j] == 15:
#             print(list_num[i], list_num[j])
#             break

# for i in range(len(list_num)):
#     for j in range(i+1,len(list_num)):
#         if list_num[i]+list_num[j] == 15:
#             print(list_num.index(list_num[i]), list_num.index(list_num[j]))
#             break


