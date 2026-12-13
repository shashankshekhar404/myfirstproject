#Write a Python program to merge two lists in to a single list.
from os import write

lst1=[1,2,3,4,5,6]
lst2=[7,15,9,8]
lst=[]

for i in lst1:
    lst.append(i)

for i in lst2:
    lst.append(i)

print(lst)




#Write a Python program to remove duplicate elements from a list.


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

#Write a Python program to remove all elements from a set one by one using a loop.
st={52,12,32,85,96,45}

while st:
    st.pop()

print(st)


#Write a Python function that accepts a list and returns the sum of all elements.


def sum_elements(n):
    sum=0
    for i in n:
         sum=sum+i
         return sum

n=[1,2,3,4,5]
res=sum(n)
print(res)


#. Write a Python function that uses *args to accept multiple numbers and return
#their average.
def average(*numbers):
    total = 0
    count = 0

    for num in numbers:
        total = total + num
        count = count + 1

    return total / count


print(average(10, 20, 30, 40))







#
#
# from turtle import*
#
# bgcolor("black")
# speed(0)
# hideturtle()
#
# for i in range(160):
#     color("white")
#     circle(i)
#     color("blue")
#     circle(i*0.8)
#     right(7)
#     forward(7)
#
# done()



#Write a Python function to calculate the area of a circle using a function.

def area_circle(r):
    area=3.14*r*r
    return area

obj=area_circle(5)
print(obj)


#gcd

def find_gcd(a, b):
    gcd = 1

    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            gcd = i

    return gcd


result = find_gcd(12, 18)

print("GCD =", result)


for i in range(1,100):
    if i %2==0:
        print("even number",i)



lt=[1,2,3,5,2,1,5]
unique=[]

for i in lt:
    if i not in unique:
        unique.append(i)

print(unique)






