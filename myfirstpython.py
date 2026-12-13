#worksheet 7 decision making if elif else:


# print("my first project")
#
# a=10
# b=20
# print(a+b)
# print("addition : ", a+b)
# c=a*b
# print("multiplication",c)
# name="shashank shekhar"
# print("my name is ", name)
# # name2=input("what's your name? ")
# # print("my brother's :",name2)
# x= int(input("value of x "))
# y=int(input("value of y "))
# divison=x/y
# print("divisonof x and y ",divison)
#
# year=int(input("enter the year:"))
# if year%4==0:
#     print("leap year 366days ")
# else:
#     print("normal year 365 days")
#
#
# number=int(input("enter the number"))
# if number%3==0 and number%5==0:
#     print("true")
# else:
#     print("false")
# amount=int(input("enter the amount"))
# bal=int(input("enter the bal"))
# if bal >= amount:
#     print("allow withdrawl")
# else:
#     print("insuffiecient balance")
#
#
# # colors=(input("enter the colors"))
# # if colors=="green":
# #     print("go")
# # elif colors=="yellow":
# #     print("wait")
# # elif colors=="red":
# #     print("stop")
# #
# # unit=int(input("enter the unit"))
# # if unit<=100:
# #     print("5 per unit")
# # elif unit<=300:
# #     print("7 per unit")
# # elif unit>=300:
# #     print("10 per unit")
# #
# #
# # amount=int(input("enter the amount"))
# # if amount>=5000:
# #     print("20% discount")
# # elif amount>=2000:
# #     print("10%discount")
# # else:
# #     print("no discount")
#
# angle=int(input("enter the angle"))
# if angle==60:
#     print("valid based on 3 sides")
# else:
#     print("invalid based on 3sides")
#
# number=int(input("enter the number"))
# palindrom=int(input("enter the palindrom"))
# if palindrom==number:
#     print("palindrom")
# else:
#     print("not palindrom")
#
#     # if ch.isalpha():
#     #     print("It is an Alphabet")
#     # elif ch.isdigit():
#     #     print("It is a Digit")
#     # else:
#     #     print("It is a Special Character")
#
#
#
#     #Write a program to check whether a character is vowel or consonant.
#


ch = input("Enter a character: ")

if len(ch) == 1 and ch.isalpha():
    if ch.lower() in "aeiou":
        print(ch, "is a Vowel")
    else:
        print(ch, "is a Consonant")
else:
    print("Please enter a single alphabet.")








