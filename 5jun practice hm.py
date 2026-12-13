
# print sum of digit

# n=5
# sum=0
# for i in range(1,n+1):
#      sum=sum+i
# print(sum)

# for i in range(10):
#     print(i)
#






# print fibonachi series
# 0,1,1,2,3,5,8,13
# n=8
# a=0
# b=1
# c=0
# for i in range(n):
#     print(a)
#     c = a + b
#     a=b
#     b=c
#
#
# num = input("Enter a number: ")
#
# largest = 0
# for digit in num:
#     if int(digit) > largest:
#         largest = int(digit)
#
# print("Largest digit:", largest)
#
#
# for i in range(1,50):
#     if i %2==0:
#         print(i)
#
# for i in range (1,50):
#     if i % 2!=0:
#      print(i)
#
#
# for i in range(1,100):
#     if i%5==0:
#
#        print(i)
#
#
# sum=0
#
# for i in range(1,101):
#     if i % 3==0:
#         sum+=i
# print("sum1=", sum)
#
# #divisible by 4
#
# #
# # for i in range(1,50):
# #     if i % 4==0:
# #         print(i)
#

#Count the number of vowels in a string.
# s="yyyyyy"
# vowel="aeiouAEIOU"
# count=0
#
# for ch in s:
#     if ch in vowel:
#        count+=1
# print(count)
# if count==0:
#     print("string does not contain any vowel")
#
#
# #Find the factorial of a number using a loop.
# n=5
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print(fact)
#
# #Print the multiplication table of a number, but only show results that are even.
# n=5
# for i in range(1,11):
#     print(n*i)


s="every work need plan"
count=0
for ch in s:
    count+=1

print(count)

res=len(s)
print(res)




s={1,2,3,4,5}
s.remove(2)
print(s)


lst = [1, 2, 2, 3, 4, 4, 5]
res=set(lst)
print(res)


#. Clear all elements from a set.
s={1,2,3,4,5}
s.clear()
print(s)


#Find the maximum and minimum values in a set.
s={58,98,56,77,23}
res=max(s)
print(res)



A = {1, 2, 3, 4}
B = {3, 4, 5, 6}
res=A.symmetric_difference(B)
print(res)

a = {1, 2}
b = {1, 2, 3, 4}

res=b.issuperset(a)
print(res)

i=1
while i<=10:
    print(8*i)
    i+=1



