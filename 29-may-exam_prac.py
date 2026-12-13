
"""
def examp_args(*args):
    print("args ",args)

examp_args(1,2,3,4,5)

print("kwargs")
def details(**kwargs):
    print(kwargs)
    print("details = ",kwargs)
    print(f"details = {kwargs}")

details(name="Sumit", age=20)

"""
import math
import tempfile


#Write a Python function to return both the quotient and remainder of two numbers.
#
# def division(num1,num2):
#     quotient = num1//num2
#     remainder = num1%num2
#     return quotient,remainder
#
# q,r = division(17,4)
# print(q,r)


#Write a function to convert Celsius to Fahrenheit.
def Celsius_Fahrenheit(celsius):
    fahrenheit = celsius * 9/5 + 32
    return fahrenheit


temp=88
print(Celsius_Fahrenheit(temp))

#Write a Python function to calculate the area of a circle using a function.
import math

def area_of_circle(radius):
    area = math.pi * radius * radius
    return area



# Example
r = 25
print("Area of circle:", area_of_circle(r))



"""
Create a tuple with 5 elements and print it.
Access the third element of a tuple.
Count how many times an element appears in a tuple.
Find the index of a given element in a tuple.
Convert a tuple into a list.
Find the maximum and minimum values in a tuple.
Concatenate two tuples.
Slice a tuple from index 1 to 4.
Check whether an item exists in a tuple.
Unpack a tuple into variables.
"""
# tup=()
# for i in range(1,11):
#     tup+=(i,)
# print(tup)
#
# print(tup[2])



#3
numbers = (10, 20, 30, 10, 40, 10)

count = numbers.count(10)

print("10 appears", count, "times")


#4
numbers = (10, 20, 30, 10, 40, 10)

ind= numbers.index(10)
print("10 appears", ind, "times")

#5
numbers = (10, 20, 30, 10, 40, 10)
my_list = list(numbers)
print(my_list)
my_set = set(numbers)
print(my_set)

res=min(numbers)
print(res)

a=(1,2,4)
res=3*a
print(res)

tup=(10,20,30,140,510,)
res=tup[1:4]
print(res)























