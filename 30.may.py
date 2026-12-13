# for i in range(10,0,-1):
#     print(i)
#
#
# n=int(input("enter the number"))
# sum1=0
# for i in range(1,n+1):
#      sum1+=i
# print(f"sum of {n} is {sum1}")
#


#Find the greater of two numbers.
#
# n1=18
# n2=20
# if n1>n2:
#    print("n1 is greater")
# else:
#     print("n2 is greater")

#Check whether a person is eligible to vote (age ≥ 18).
# age=15
# if age>=18:
#     print("eligible for vote")
# else:
#     print("not eligible")


#Find the largest among three numbers
# n1=5
# n2=1
# n3=8
# if n1>n2 and n1>n3:
#     print(f"n1 is greater {n1}")
# elif  n2>n3:
#     print(f"n2 is greater {n2}")
# else:
#     print(f"n3 is greater {n3}")

#Check whether a character is a vowel or consonant.

# char=input("enter the char ")
# vowel="aeiouAEIOU"
# if char in vowel:
#     print("the char is vowel")
# else:
#     print("the char is consonant")
#
#
# marks=int(input("enter the number "))
# if marks >= 90:
#     print(" marks grade A")
# elif marks >= 79:
#     print("grade B")
# elif marks >= 70:
#     print("grade c")
# else:
#     print("fail")
#
# n=43
# for i in range(1,11):
#     print(f"{n} X {i} = {n*i}")

#Find the sum of numbers from 1 to N.
# n=8
# sum1=0
# for i in range(1,n+1):
#     sum1=sum1+i #1, 1+2, 3+3, 6+4
# print("sum of number" ,sum1)

#Count the number of digits in a number.
n=983459# 6 dig
count = 1
while n > 9:
   n=n//10
   count+=1
   print(n)
print(count)

#Find the factorial of a number.

num1=5
fact=1
for i  in range(1,num1+1):
    fact=fact*i
print(fact)































