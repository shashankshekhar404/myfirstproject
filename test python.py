#Print the length of a string.
a= "python"
length=len(a)
print(length)


#Print the first and last character of a string.
a="hellopython"
print("first character",  a[0])
print("last character",a[-1])


a={1,2,3,4,5}
b={1,2,}

res=a. issubset(a)
print(res)



#Writea Pythonprogram to  add a newe element to aset and remove an existingelement.

st1={1,2,3,4,5}
st1.add(7)
st1.remove(5)
print(st1)

#. Write a Python program to remove all duplicate values from a list using a set.

numbers = [1, 2, 3, 4, 6 ,4, 5, 1,6]

unique_numbers = list(set(numbers))

print("Original List:", numbers)
print("List after removing duplicates:", unique_numbers)




n= 5
for i in range(1,n+1):
    print("square of a number ",i*i)

def add(a,b):
    return a+b


result=add(85,95)
print("add of two number ",result)


#square of number

# def Square(n):
#     return n*n
#
# number=int(input("enter the number"))
# print("square of number",  Square(number))
#
#
# #check even number or not.
# def check_even_odd(num):
#     if num % 2==0:
#         return "Even"
#     else:
#         return "Odd"
#
# n = int(input("Enter a number: "))
# print(check_even_odd(n))

#voting
# num=int(input("enter the number" ))
# if num>=18:
#     print("allow to vote")
#
# else:
#     print("not allow ")
#
#
#
# #print the large number :
# num=int(input("enter the number "))
# num1=int(input("enter the number "))
# if num > num1:
#     print("large number ")
# elif num1>num:
#     print("num1 is largest number")
#
# else:
#     print("both are equal number")
#
# #Check Divisibility
# num=int(input("enter the number "))
# if num % 5==0:
#     print("divisible by 5")
# else:
#     print(" not divisible ")
#
#
#
# #Find Largest of Three Numbers
#
#Input three numbers.
#Print the largest number.


num1=int(input("enter the number "))
num2=int(input("enter the number "))
num3=int(input("enter the number "))
if num1>num2:
    print("num1 is largest number")
elif num2>num3:
    print("num2 is largest")
elif num3>num1:
    print("num3 is largest")
else:
    print("all number are equal")

#Check Character Type

#Input a character.
#Check whether it is:
#Alphabet
#Digit
#Special Character.

ch=input("eneter the ch")

if ch.isalpha():
    print("alphabet")
elif ch.isdigit():
    print("digit")
else:
    print("special character")


a = [3, 1, 2]

print(a.sort())

#Write a function multiply(a, b) and pass two positional arguments.
def Multiply(a,b):
    return(a*b)

obj=Multiply(50,2)
print(obj)



#keyword argument
def Multiply(a,b):
    return(a*b)

res=Multiply(a=10, b=20)
print(res)



#Write a function area(length, width) to calculate the area of a rectangle.
def Area(length,width):
    return(length*width)


obj=Area(80,20)
print(obj)


#reate a function student(name, marks, grade) and display the details.


def student(name ,marks ,grade):
    return  f"name is {name},marks is {marks},grade is {grade}"


print(student("Sohan",495,"A+"))

#Write a function count_chars(text) that returns the number of characters in a string.
def count_char(text):
    return len(text)

text=input("enter the character")
print("number of charc ",  count_char(text))



#reverse a string.







