
#15. Reverse Words  [ +++
# s = "I Love Java"
# rev = ""
# for i in s:
#     rev = i+rev+" "
# print(rev)  #avaJ evoL I

s = "I Love Java"
spl = s.split(" ")
for i in range(len(spl)-1,-1,-1):
    print(spl[i], end=" ")  #Java Love I