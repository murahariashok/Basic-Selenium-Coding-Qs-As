
#Find the longest word in a sentence

# words = "Python is a programming language"
# list =[]
# list1 = []
# for i in words.split(" "):
#     list.append(len(i))
#     list1.append(i)
# print(list) #[6, 2, 1, 11, 8]
# print(list1) #['Python', 'is', 'a', 'programming', 'language']

words = "Python is a programming language"

logest_word = ""

for i in words.split(" "):
    if len(i) > len(logest_word):
        logest_word = i
print(f" longest word is : {logest_word}")
print(f"length of the longest word : {len(logest_word)}")
