#Write a Python program to create a list of 10 integers and print all elements using a loop.
from cmath import sqrt
from multiprocessing.reduction import duplicate
from operator import index
from os import write

lst=[]

for i in range(1,11):
    lst.append(i)

print(lst)


#Write a Python program to find the sum of all elements in a list using a loop.
lst=[12,5,6,8,9,3]
total=0
for i in lst:
    total=total+i
print(total)


#Write a Python program to count how many even and odd numbers are in a list.
lst=[2,5,8,9,4,6,7,11,12,17]
count=0
for i in lst:
    if i % 2==0:
        count+=1
print(count,"odd")
print(count,"even")


#Write a Python program to remove duplicate elements from a list.
lst=[1,2,1,5,8,7,2,3,7,3]
duplicate=[]

for i in lst:
    if i not in duplicate:
        duplicate.append(i)
print(duplicate)


#Write a Python program to reverse a list using a loop.


lst=[1,2,3,5,6,8,9]
reverse=[]

for i in range(len(lst)-1,-1,-1):
    reverse.append(lst[i])
print(reverse)

#Write a Python program to merge two lists in to a single list.
lst1=[1,2,3,5,8,9]
lst2=[12,15,22,66,88]
lst=[]

for i in lst1:
    lst.append(i)

for i in lst2:
    lst.append(i)

print(lst)


numbers = [1, 2, 2, 3, 3, 3, 4]

frequency = {}

for i in numbers:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1

print(frequency)


#Write a program to check whether a list is a palindrome.
lst=[1,2,5,67,1]


reverse = []

for i in range(len(lst) - 1, -1, -1):
    reverse.append(lst[i])

if lst == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")


#Write a Python program to find the second largest number in a list.


lst=[25,15,86,95,23]

largest = float('-inf')
second_largest = float('-inf')

for i in lst:
    if i > largest:
        second_largest = largest
        largest = i
    elif i > second_largest and i != largest:
        second_largest = i

print("Second largest:", second_largest)

#reverse

numbers = [1, 2, 3, 4, 5]

reverse = []

for i in numbers:
    reverse.insert(0, i)

print(reverse)



d = {'a': 10, 'b': 20, 'c': 40, 'd': 30}

max_key = ""
max_value = 0

for key, value in d.items():
    if value > max_value:
        max_value = value
        max_key = key

print("Key:", max_key)


#Write a Python program to create a nested list and print each element separately


# Write a Python program to insert an element at a given position in a list.

numbers = [12, 57, 89, 10, 45]

numbers.insert(3, 20)

print(numbers)


#Write a Python program to create a tuple of 10 numbers and print all elements using a loop
numbers=[1,2,3,45,88,85,65,74,22,96]
tup=()
for i in numbers:
    tup=tup+(i,)
print(tup)

tuple(numbers)




#.Write a Python program to find the sum of all elements in a tuple using a loop.
tup=(1,2,3,5,6,9)
sum=0
for i in tup:
    sum=sum+i
print(sum)

#.Write a Python program to search for a given element in a tuple and display its index.
numbers = (10, 20, 30, 40, 50)

search = 30

for i in range(len(numbers)):
    if numbers[i] == search:
        print("Element found at index:", i)


#Write a Python program to create a tuple of squares of the first n natural numbers.
tup=(1,2,3,4,5)

for x in tup:
      print(x*x)



#.Write a Python program to sort a tuple in ascending order and display the result as a tuple.
numbers = (40, 10, 30, 20, 50)

result = []

for i in numbers:
    result.append(i)

for i in range(len(result)):
    for j in range(i + 1, len(result)):
        if result[i] > result[j]:
            result[i], result[j] = result[j], result[i]


result = tuple(result)

print(result)

#Write a Python program to merge two tuples into a single tuple.

tup1=(1,2,45,85,9,63,7)
tup2=(5,8,9,70,10)
result=()
for i in tup1:
        result=result+(i,)

for j in tup2:
        result+=(j,)
print(result)


#29.Write a Python program to remove an element from a tuple without using type conversion.
numbers = (10, 20, 30, 40, 50)

remove = 30

index = numbers.index(remove)

result = numbers[:index] + numbers[index + 1:]

print(result)

#prime  number:
for num in range(2, 101):
    is_prime = True

    for i in range(2, num):
        if num % i == 0:
            is_prime = False
            break

    if is_prime:
        print(num)



#Write a Python program to count the number of digits in a given number.
d=1,5,7,8,96,23,55,66
count=0

for i in d:
      count+=1

print(count)



#Write a Python program to reverse a given number using a loop

d=[45,54,62,85,96,25,63,45,63]

reverse=[]


for i in d:
    if i not in reverse:
        reverse.insert(0,i)
print(reverse)


#Write a Python program to print the multiplication table of a given number (up to 10)
n=8

for i in range(1,11):
    print(i*n)


# factorial of number


 #n=5
# fact=1
# for i in range(1,n+1):
#     fact=fact*i
#      print("factorial of number",fact)

#multiplcation of numbers
t=1,2,5,6,30
mul=1
for i in t:
    mul=mul*i
print(mul)

#Write a Python program to calculate the average of n numbers entered by the user using a loop
t=1,2,3,5,6,7,8
avg=()
total=0
for i in t :
    total=total+i
avg=total/len(t)

print(avg)

print(len(t))



#15. How can you stop only the inner loop in a nested loop?
for i in range(1, 4):
    print("Outer:", i)

    for j in range(1, 6):
        if j == 3:
            break
    print("Inner:", j)

for j in range(1, 6):
        if j == 3:
            break

print("Inner:", j)

#gcd greatest common divisor
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

gcd = 1

for i in range(1, min(a, b) + 1):
    if a % i == 0 and b % i == 0:
        gcd = i

print("GCD =", gcd)


#Write a Python program to display the first n terms of the Fibonacci series using a loop.


n=5
a=0
b=1

for i in range(n):
    print(a)
    c=a+b
    a=b
    b=c

def student(**kwargs):
    print(kwargs)

student(name="rajveer",age=25, city="Delhi")


text = "aabcdccbcaaa"
freq = {}
for ch in text:
    if ch not in freq:
        freq[ch] = 1
    else:
        freq[ch] += 1
print(freq)
result = ""
for key, value in freq.items():
    result += key + str(value)

print(result)




square = lambda x: x * x

print(square(5))



student = {
    "name": "Sumit",
    "age": 22,
    "city": "Bangalore"
}

value = student.get("age")

print(value)


square = lambda x: x * x

num = int(input("Enter a number: "))

print("Square =", square(num))



import string

text = "Hello! How are you?"

result = ""

for ch in text:
    if ch not in string.punctuation:
        result += ch

print(result)

#remove duplicates

numbers = [1, 2, 3, 2, 4, 1, 5]

result = list(set(numbers))

print(result)



#without using set
numbers = [1, 2, 3, 2, 4, 1, 5]

result = []

for num in numbers:
    if num not in result:
        result.append(num)

print(result)


#count
numbers = [1, 2, 3, 2, 4, 1, 5, 3]

count = len(set(numbers))

print("Distinct count:", count)




from itertools import permutations

text = "ABC"

result = permutations(text)

for p in result:
    print("".join(p))




   # reverse dictionary


student = {
    "name": "Sumit",
    "age": 22,
    "city": "Bangalore"
}

reversed_dict = {}

for key, value in student.items():
    reversed_dict[value] = key

print(reversed_dict)


#find key by value

student = {
    "name": "Sumit",
    "age": 22,
    "city": "Bangalore"
}

value = input("Enter the value: ")

for key, val in student.items():
    if str(val) == value:
        print("Key =", key)
        break
else:
    print("Value not found")



#courses enrolled

courses = {
    "Python": ["Amit", "Rahul", "Priya", "Neha"],
    "SQL": ["Rahul", "Neha", "Karan"]
}

students = set(courses["Python"]) & set(courses["SQL"])

print(students)




dict1 = {
    "a": 10,
    "b": 20
}

dict2 = {
    "c": 30,
    "d": 40
}

dict1.update(dict2)

print(dict1)

#merge and add two dictionaries

from collections import Counter

dict1 = {
    "a": 10,
    "b": 20,
    "c": 30
}

dict2 = {
    "b": 5,
    "c": 15,
    "d": 40
}

result = Counter(dict1) + Counter(dict2)

print(dict(result))



#merge and multiply two dictionaries
dict1 = {
    "a": 10,
    "b": 20,
    "c": 30
}

dict2 = {
    "b": 5,
    "c": 15,
    "d": 40
}

result = {}

for key in dict1:
    if key in dict2:
        result[key] = dict1[key] * dict2[key]

print(result)





#greater of dictionaries.

student = {
    "A": 85,
    "B": 92,
    "C": 78,
    "D": 95
}

largest = max(student.values())

print("Largest value:", largest)



student = {
    "A": 85,
    "B": 92,
    "C": 78,
    "D": 65,
    "E": 50
}

for key, value in student.items():
    if value > 70:
        print(key, ":", value)




#find the sum of all values



#without built in method
student = {
    "A": 85,
    "B": 92,
    "C": 78,
    "D": 65
}

total = 0

for value in student.values():
    total += value

print("Sum =", total)


#symmetric difference

set1 = {1, 2, 3, 4, 5}
set2 = {4, 5, 6, 7, 8}

result = set1.symmetric_difference(set2)

print(result)



sentence = "python is easy and python is powerful language"

words = sentence.split()

unique_words = set(words)

print("Unique words are:")

for word in unique_words:
    print(word)




student = {
    "A": 85,
    "B": 92,
    "C": 78,
    "D": 65
}

total = 0

for value in student.values():
    total += value

average = total / len(student)

print("Average =", average)




student = {
    "name": "Sumit",
    "age": 22,
    "city": "Bangalore"
}

result = list(student.items())

print(result)







