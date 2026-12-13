# Q2
# dt={"a":10,"b":20,"c":30}
# dt2= sum(dt.values())
# print(dt2)
from sys import addaudithook

# Q2
# dict1={"a":10,"b":20}
# dict2= {"b":30, "c":40}
# dict3
# print(dict3)



#Q3



# dict1={"a":26, "b":60, "c":45,"d":80}
# dict2={}
# for key,value in dict1.items():
#     if value > 50:
#         dict2[key]=value
# print(dict2)

list1=[1,2,3,4,5,6]
# for i in list1:
#     if i%2==0:
#         print(i, " is even")
#     else:
#         print(i, " is odd")
#
# index=0
# while index < 6:
#     if list1[index]%2==0:
#         print(list1[index], " is even")
#     else:
#         print(list1[index], " is odd")
#     index= index + 1



#1.Write a function that takes a list and returns a new list of squares using lambda + map.


def square_list(numbers):
    return list(map(lambda x: x**2, numbers))


nums = [1, 5, 10, 11, 12]
result = square_list(nums)

print(result)


#2. Write a function to filter all even numbers from a list using lambda + filter.
def filter_even(numbers):
    return list(filter(lambda x: x % 2 == 0, numbers))

# nums = [1, 2, 3, 4, 5, 6, 7, 8]
#
# result = filter_even(nums)
#
# print("Even numbers:", result)
#


#3. from functools import reduce
from functools import reduce
def multiply_list(numbers):
    result = reduce(lambda x, y: x * y, numbers)
    return result

numbers = [1, 2, 3, 4, 5]

print(multiply_list(numbers))






#Write a Python program to search for a specific key in a dictionary.
tp1={"name":"Rahul","class":"10th","school": "DELHI PUBLIC SCHOOL" }
tp2={"city":"Delhi","ROLL_NO":45 }

print(tp1["name"])

#. Write a Python program to count the total number of keys in a dictionary.
count=0
for key,value in tp1.items():
    count+=1
print(count)


# tp1.update(tp2)
#
# print(tp1)
#Write a Python program to merge two dictionaries in to one.



for key ,value in tp2.items():
    tp1[key]=value
print(tp1)



#Write a Python program to find the maximum and minimum value in a dictionary
#of numbers.






dict1={"a":26, "b":60, "c":45,"d":80}
# dict2={}
# for key,value in dict1.items():
#      if value > 50:
#          dict2[key]=value
# print(dict2)

count=0
max_num=numbers[0]
for k,v in dict1.items():
    if v >max_num:
        max_num=v

print(max_num)

#Write a Python program to create a dictionary from two lists (one of keys and one of values).
key=["a","b","c","d","e"]

value=["amit","rohan","Sohan",9,8]

dt={}

for i in range(len(key)):
    dt[key[i]]=value[i]

print(dt)


    #Write a Python program to sort a dictionary by its keys


dt = {"d": 40, "a": 10, "c": 30, "b": 20}

result = {}

for key in sorted(dt):
    result[key] = dt[key]

print(result)

dt={"d": 85, "a": 63, "c": 52, "b": 20}
for value in sorted(dt):
    result[value]=dt[value]

print(result)


#Write a Python program to calculate the average of all values in a dictionary
dt = {'a': 63, 'b': 20, 'c': 52, 'd': 85}

count = 0
total = 0

for value in dt.values():
    total = total + value
    count += 1

avg = total / count

print(avg)


#Write a Python program to check if two dictionaries are equal.

dict1={'a': 63, 'b': 20, 'c': 52, 'd': 85}
dict2={'a': 10, 'b': 20, 'c': 30, 'd': 40}

for k,v in dict1.items():
    if dict1[k]==dict2[k]:
        print("both are equal")

    else:
        print("not equal")


#Write a Python program to convert a dictionary in to a list of tuples .

dt = {'a': 63, 'b': 20, 'c': 52, 'd': 85}

result = []

for k, v in dt.items():
    result.append((k, v))

print(result)


res=list(dt.items())
print(res)




sentence = "python is easy and python is powerful"

words = sentence.split()

frequency = {}

for word in words:
    if word in frequency:
        frequency[word] = frequency[word] + 1
    else:
        frequency[word] = 1

print(frequency)


