#write program to do arithmatic operations using class and function

def arithmatic(a,b):
    return a+b

print(arithmatic(5,10))

class Calculator:

    def add(self,a,b):
        return a+b

    def sub(self,a,b):
        return a-b
    def multiply(self,a,b):
        return a*b
    def division(self,a,b):
        return a//b

calc=Calculator()
print("addition",calc.add(12,15))




#. Write a Python function that uses *args to accept multiple numbers and return
#their average.

def average(*args):
    total = 0

    for i in args:
        total = total + i

    return total / len(args)


print(average(10, 20, 30, 40, 50))



#Write a Python function that uses **kwargs to display student details.

def student(**kwargs):
    print(kwargs)

student(name="rajveer",age=25, city="Delhi")


x=10

def display():
    print(x)

display()



#Write a Python program to demonstrate the use of a global variable inside a function.


def change():
    global x
    x=20
change()
print(x)



#Write a Python function to return both the quotient and remainder of two numbers
def division(a, b):
    quotient = a // b
    remainder = a % b

    return quotient, remainder


q, r = division(17, 5)

print("Quotient:", q)
print("Remainder:", r)


# Write a function to convert Celsius to Fahrenheit.
def celsius_to_fahrenheit(celsius):
    fahrenheit = (celsius * 9 / 5) + 32
    return fahrenheit


print(celsius_to_fahrenheit(25))



#Write a function to calculate the power of a number using recursion.

def power(base, exponent):
    if exponent == 0:
        return 1

    return base * power(base, exponent - 1)


print(power(2, 3))

numbers = [1, 2, 3, 2, 4, 5, 3, 6]

duplicates=[]

for i in numbers:
    if i not in duplicates:
        duplicates.append(i)
print(duplicates)


text = "hello"
reverse = ""

for char in text:
    reverse = char + reverse

print(reverse)


#find missing numbers
numbers = [1, 2, 3, 5, 6]

n = 6

expected = n * (n + 1) // 2

actual = 0
for i in numbers:
    actual = actual + i

missing = expected - actual

print(missing)


#count frequency

numbers = [1, 2, 2, 3, 3, 3, 4]

frequency = {}

for i in numbers:
    if i in frequency:
        frequency[i] = frequency[i] + 1
    else:
        frequency[i] = 1

print(frequency)

#find maximum without max


numbers = [10, 25, 5, 40, 15]

maximum = numbers[0]

for i in numbers:
    if i > maximum:
        maximum = i

print("Maximum:", maximum)



#write a program find common elements
list1 = [1, 2, 3, 4, 5]
list2 = [3, 4, 5, 6, 7]

common = []

for i in list1:
    if i in list2:
        common.append(i)

print(common)


#remove duplicates
numbers = [1, 2, 2, 3, 4, 4, 5, 3]

unique = []

for i in numbers:
    if i not in unique:
        unique.append(i)

print(unique)


# find pairs whose sum equals to target;
numbers = [1, 2, 3, 4, 5]
target = 5

for i in range(len(numbers)):
    for j in range(i + 1, len(numbers)):
        if numbers[i] + numbers[j] == target:
            print(numbers[i], numbers[j])


text = "aaabbc"

compressed = ""
count = 1

for i in range(len(text) - 1):
    if text[i] == text[i + 1]:
        count = count + 1
    else:
        compressed = compressed + text[i] + str(count)
        count = 1

compressed = compressed + text[-1] + str(count)

print(compressed)


n=5
for i in range(1,11):
    print(i*n)






for i in range(1, 5):
    print("* " * i)

class Student:
    def __init__(self, name):
        self.name = name

OBJ = Student("Sumit")

print(OBJ)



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




def cigar_party(cigars, is_weekend):
    if is_weekend:
        return cigars >= 40
    else:
        return 40 <= cigars <= 60

print(cigar_party(30, False))
print(cigar_party(50, False))
print(cigar_party(70, True))


#
# def squirrel_play(temp, is_summer):
#     if is_summer:
#         return temp >= 60 and temp <= 100
#     else:
#         return temp >= 60 and temp <= 90







