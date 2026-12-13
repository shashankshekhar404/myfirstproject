#compress string problem
#input:"aabcccccaaa"
#expectedoutput:"a2b1c5a3"
from idlelib.browser import browseable_extension_blocklist

# text= "aabcccccaaa"
# freq={}
# for i in  text:
#
#     if  i not in freq:
#          freq[i]=1
#     else:
#         freq[i]+=1
# print(freq)
#
#
#  find all pairs with sum problem:  find all pairs that sum to target:
#  input:[1,2,3,4,5] sum 5
#  expected output:[(1,4).(2,3)]
#
# numbers = [1, 2, 3, 4, 5]
# target = 5
#
#pairs = []
#
# for i in range(len(numbers)):
#     for j in range(i + 1, len(numbers)):
#         if numbers[i] + numbers[j] == target:
#             pairs.append((numbers[i], numbers[j]))
#
# print(pairs)

#list sorting problem:sort all list ascending order without using any built in methods:
numbers = [5, 2, 8, 1, 3]

for i in range(len(numbers)):
    for j in range(0, len(numbers) - i - 1):
        if numbers[j] > numbers[j + 1]:
            # swap
            numbers[j], numbers[j + 1] = numbers[j + 1], numbers[j]

print(numbers)


#symetric difference  without using built in  method
A = {1, 2, 3, 4}
B = {3, 4, 5, 6}

result = set()

for x in A:
    if x not in B:
        result.add(x)

for x in B:
    if x not in A:
        result.add(x)

print(result)

#
# missing number :find   a missing number  in first  natural numbers.
# input[3,7,1,2,8,4,5]
numbers = [3, 7, 1, 2, 8, 4, 5]

n = 8

expected_sum = n * (n + 1) // 2

actual_sum = 0

for i in numbers:
    actual_sum = actual_sum + i

missing = expected_sum - actual_sum

print(missing)



# invert dictionary with duplicate value for given dictionary
# input={'a':1,"b":2,'c':1,"d":2,"e":3}

text ={'a':1,"b":2,'c':1,"d":2,"e":3}

output={}
for key ,value in text.items():
    if value not in output:
        output[value] = []

    output[value].append(key)

print(output)


#fibonacci series:




n=8
a=0
b=1

for i in range(n):
    print(a)
    c=a+b
    a=b
    b=c




# class Book:
#     def __init__(self,title,author):
#         self.title=title
#         self.author= author
#
#     def display_info(self):
#         print(f"title:{self.title},author:{self.author}")
#
#
#     class user :
#         def __init__(self,name,max_books):
#             self.name= name
#             self.max_books=max_books
            


#. Write a Python function to calculate the factorial of a number using recursion.
#
# def factorial(n):
#     fact=1
#     for i in range(1,n+1):
#         fact*=i
#         return fact
#
# print(factorial(5))






def factorial(n):
    result = 1

    for i in range(1, n + 1):
        result = result * i

    return result


print(factorial(5))

#. Write a Python function to calculate the area of a circle using a function.


def area_circle(r):
    area=3.14*r*r
    return area

print(area_circle(5))


#Write a Python function that accepts a list and returns the sum of all elements.

def sum_list(numbers):
    total = 0

    for i in numbers:
        total = total + i

    return total


numbers = [10, 20, 30, 40]
print(sum_list(numbers))



#Write a Python function to check whether a string is a palindrome.

def palindrome(st):
    if st == st[:-1]:
        return "palindrome"
    else:
        return "not palindrome"

st="madam"
print(palindrome(st))




def reverse_word(s):
        rev=""
        rev =s[::-1]
        print("Reversed word:",rev)

def is_palindrome(rev,s):
        if rev == s:
            print("Palindrome")
        else:
            print("Not Palindrome")


reverse_word("madam")       
is_palindrome("madam","madam")