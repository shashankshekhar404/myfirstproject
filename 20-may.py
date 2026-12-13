lst1=[1,2,3,4,5,6]
lst2=[7,15,9,8]
lst=[]

for i in lst1:
    lst.append(i)

for i in lst2:
    lst.append(i)

print(lst)




#Write a Python program to remove all duplicate values from a list using a set.

# t=[12,52,12,33,66,52,76,66]
#
# unique={}
#
# for i in t:
#     found = False
#
#     for j in unique:
#         if i == j:
#             found = True
#             break
#
#     if found == False:
#         unique += 1
#
# print(unique)
#


#Write a Python program to count the number of elements in a set
t={52,66,85,96,35,87,48}

count=0
for  i in t:
    count+=1

print(count)







st={52,12,32,85,96,45}

while st:
    st.pop()

print(st)


#find anagram

word1 = "listen"
word2 = "silent"

freq1 = {}
freq2 = {}

for ch in word1:
    if ch in freq1:
        freq1[ch] += 1
    else:
        freq1[ch] = 1

for ch in word2:
    if ch in freq2:
        freq2[ch] += 1
    else:
        freq2[ch] = 1

if freq1 == freq2:
    print("Anagram")
else:
    print("Not anagram")