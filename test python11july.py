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



#merge and multilply two dictionaries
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

student = {
    "A": 85,
    "B": 92,
    "C": 78,
    "D": 65
}

total = sum(student.values())

print("Sum =", total)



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


#symetric difference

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

average = sum(student.values()) / len(student)

print("Average =", average)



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