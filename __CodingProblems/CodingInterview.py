# a = 10
# a =20
# print(a)

# 58697   #[7, 90, 600, 8000, 50000]
# number = 58697
# list_num = []
# place =1
# while number>0:
#     rem = number%10
#     list_num.append(rem*place)
#     place*=10
#     number//=10

# print(list_num)

#

# number = "658488" #><><=
# result = ""
# for i in range(len(number)-1):
#     if number[i]>number[i+1]:
#         result+=">"
#     elif number[i]<number[i+1]:
#         result+="<"
#     else:
#         result+="="
# print(result)

# #"aaabb" true  "ababb" false
# word = "aaabb"

# seen = set()
# prev = ""

# for ch in word:
#     if ch != prev:
#         if ch in seen:
#             print(False)
#             break
#         seen.add(ch)
#     prev = ch
# else:
#     print(True)

# words="Java is a programming language"  #Language Programming A Is Java
# word =words.split(" ")
# result=""
# for i in range(len(word)-1,-1,-1):
#     # print(i)
#     # print(word[i])
#     result = result+word[i].title()+" "

# print(result)

# swiss and w
# word ="swiss"
# dict ={}

# for i in word:
#     if i in dict:
#         dict[i]+=1
#     else:
#         dict[i]=1

# for k in dict:
#     if dict[k]==1:
#         print(k)
#         break


# count of frequency of each character
# name ="Murahari Asok"

# dict ={}

# for i in name.lower().replace(" ",""):
#     if i in dict:
#         dict[i]+=1
#     else:
#         dict[i]=1
# print(dict)

# num =[1,2,3,5,6]  #4

# max_num = max(num)
# expected = max_num*(max_num+1)//2
# atcul = sum(num)
# print(expected-atcul)

# 1raj3# and 1jar#

# word1 ="1raj3#"
# word =list(word1)
# for i in range(len(word)):
#     for j in range(i+1, len(word)):
#         if word[i] == "r" and word[j] == "j":
#             word[i],word[j] = word[j] ,word[i]


# word="".join(word)
# print(word)

# rajeev and  rajeav

# word = "rajeev"

# lst = list(word)
# r_word =lst.index("a")
# l_word= lst.index("e")

# lst[r_word],lst[l_word]  =lst[l_word],lst[r_word]

# word = word.join(lst)
# print(word)


word = "rajeev"
lst = list(word)

r_index = lst.index("a")
j_index = lst.index("e")

# Swap
lst[r_index], lst[j_index] = lst[j_index], lst[r_index]

word = "".join(lst)

print(word)
