
#Find duplicate characters in a string
word ="Programming"
set1 = set()
for i in word:
    if word.count(i)>1:
        set1.add(i)
print(set1)  # {'m', 'r', 'g'}

#Remove Duplicates from List

list = [23,45,34,87,95,23,34,78,56,45,56,23]
rev_dup = []
rev_duporg = []
for i in list:
    if (list.count(i)>1 and i not in rev_dup):
        rev_dup.append(i)
    elif (list.count(i) >= 1 and i not in rev_dup ):
        rev_duporg.append(i)

print(rev_dup)
print(rev_duporg)
print(set(list))  #{34, 45, 78, 23, 87, 56, 95}
num = set()
for i in list:
    if i not in num:
        num.add(i)

print("unique numbers is  ",num)


###########################################################
#find duplicate charecters in string
word ="Programming" #{'g', 'r', 'm'}
word_set = set()

for i in word:
    if word.count(i)>1 and i not in word_set:
        word_set.add(i)
print(word_set)


#Remove Duplicates from List
list = [23,45,34,87,95,23,34,78,56,45,56,23] #{34, 45, 78, 23, 87, 56, 95}

numbers = set()
for i in list:
    if i not in numbers:
        numbers.add(i)
print(numbers) #{34, 45, 78, 23, 87, 56, 95}

#return only duplicate values #[23, 45, 34, 56]
list = [23,45,34,87,95,23,34,78,56,45,56,23]
num = set()
for i in list:
    if (list.count(i)>1 and i not in num):
        num.add(i)
print(num)

##return only unqie without duplicate values
list = [23,45,34,87,95,23,34,78,56,45,56,23]
num1 = set()
for i in list:
    if (list.count(i) == 1 and i not in num1):
        num1.add(i)
print(num1)