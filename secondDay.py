#1. Write a program to check whether a number is even or odd using modulus operator.
from encodings import iso2022_jp, normalize_encoding
from gc import is_finalized
from operator import truediv
from selectors import SelectSelector

#
# n=int(input("enter value of n:"))
#
# if n%2==0:
#     print(n," is even")
# else:
#     print(n," is odd")

#==========================================================

# 2. Write a program using logical operators to check:
# Age > 18 ==> major AND salary > 20000
# age=18
# sal=20000
# if age > 18 and sal > 20000:
#    print("person is major")
# else:
#     print("is minor")

#==========================================================


# Write a program that checks if a number is divisible by 4 .
#
# x=int(inputenter value of x"))
# if x%4==0:
#     print("remainderiszero")
# else:
#     print("valueofremainder")
#print(10 or 0 and 5)

# print(10 or 5)
print(5 or 10)
print("a" or 3)
print(0 or "a")
print(1 or 0)
print("" or {})
print(0 or 1)

x=10
print(x,type(x))
bill=45.7
print(bill,type(bill))
a=45
b=5.5
res=a+b
print(res,type(res))





print(0 or 5 and 10)
d=True
print(d,type(d))
a=20j
print(a,type(a))
a=10
b=2.5
res=a+b
print(res,type(res))



#conditional statement

num=int(input("enter the num"))
if num>0:
    print("positive")
elif num==0:
    print("zero")
elif num<0:
    print("negative")

age=int(input("enter the  age"))
if age>=18:
    print(" you are elgible to vote")
else:
    print("you are not eligible to vote")



marks=int(input("enter the marks "))
if marks>=90:
    print("grade A")
elif marks>=75:
    print("grade B")
elif marks>=50:
    print("grade c")
else:
    print("fail")


year = int(input("Enter a year: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year, "is a leap year")
else:
    print(year, "is not a leap year")

