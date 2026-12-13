

#
# for i in range(1,5):
#     print(i)
#
#
# for i in range(50,0,-1):
#     print(i)
#
# n=20
#
# for i in range(1,n+1):
#     if i%2==0:
#         print("even number",i)
#
#
# n=int(input("enter the number" ))
# for i in range(1,n+1):
#     if i %2!=0:
#         print("odd number" ,i)
#
#
#
# n=5
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
# print("factorial of number",fact)
#
#
#
# num=1,2,3,4,5
# sum=0
# for i in num:
#     sum=sum+i
#     print("sum of number",sum)
#
#
# #average number
# n=[1,2,3,4,5,6]
# total=0
# for i in n:
#     total=total+i/len(n)
#     print(" the average value" , total)
#
#
# #Write a Python function to calculate the area of a circle using a function.
# r=int(input("enter the radius"))
#
# total=3.14*r
# print("area of circle", total)
#
#
#
# # palindrome
#
# text=input("enter the word")
# rev=text[::-1]
# if text == rev:
#     print("pallindrom")
# else:
#     print("not palindrom")
#

text=input("enter the word")
vo="aeiouAEIOU"
count=0
for i in text:
    if i in vo:
        count+=1

print(count)


#
# i=1
# while i<=10:
#     print(3*i)
#     i+=1



#4. Find the smallest number in a list using a loop.
list=[98,60,96,16,90]
smallest=list[0]
for i in range(len(list)):
    if smallest>list[i]:
        smallest=list[i]
print(smallest)



list=[5,8,9,23,75]
count=0
for i in list:
    count+=len(str(i))
print(count)


#find the largest number in alist using loop

list2=[85,155,168,28,245,98]
max_number=list2[0]
for  i in range(len(list)):
      if max_number < list2[i]:
          max_number=list2[i]
print(max_number)


#count  even number.

n=4,5,8,9,6,10,7,12,15,17,21,22
count=0
for i in n:
    if  i % 2==0:
        count+=1
print("count of even num" ,count)




d=["name","class", "age"]
d2=["ramesh",12,15]
res=dict(zip(d,d2))
print(res)



#Remove Duplicates Preserve Order Problem: Remove duplicates but preserve
#original order.
# Input: [3, 1, 2, 3, 2] Expected Output: [3, 1, 2]
input=[3,1,2,3,2]
output=[]
for i  in input:
    if i not in output:
        output.append(i)
print(output)

#2.Sort Dictionary by Keys: sort the given dictionary by their Values.
#Input: {'b':3,'a':1,'c':2}
#Expected Output: {'a':1,'c':2,'b':3}

input={'b':3,'a':1,'c':2}
res=dict(sorted(input.items()))
print(res)


d = {'a': 10, 'b': 20, 'c': 40, 'd': 30}

max_key = ""
max_value = 0

for key, value in d.items():
    if value > max_value:
        max_value = value
        max_key = key

print("Key:", max_key)

n=10

for i in range(n+1):
    if i %2 ==0:
        print("even number", i)
    else:
        print("odd number", i)

n=5
for i in range(1,11):
    print(i*n)


numbers = [1, 2, 3, 4, 5]

reverse = []

for i in numbers:
    reverse.insert(0, i)

print(reverse)



#count the number off words

text ="helloworld"
count=0

for i in range(len(text)):
    count+=1
print(count)


def decorator(func):

    def wrapper():
        print("Before function")
        func()
        print("After function")

    return wrapper






@decorator
def hello():
    print("Hello")


hello()













