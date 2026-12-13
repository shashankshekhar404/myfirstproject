#string

# str = "sameer shekhar"
#
# str = "shashank shekhar"


# str[0]="h"
# str="H" + str[1:]
# print(str)

#write a Python program to accept a string from the user and display it in reverse order.
# s=input("enter the word")
# rev=s[::-1]
# print(rev)

# str="python"
# print(str[::-1])


# str = "apple"
# print(str[-3:-1])
# print(str[1:3])

#Write a Python program to count the number of vowels and consonants in a given string.
# S=input("Enter a string: ")
# vowels="aeiouAEIOU"
# v=0 #1,
# c=0 #1,2
# for st in S:  #sameer
#     if st in vowels:
#         v=v+1
#     else:
#         c=c+1
#
# print("Number of vowels:", v)
# print("Number of consonants:", c)


#Write a Python program to check whether a given string is a palindrome or not.
#
# s= input("Enter a string: ")
# rev=(s[::-1])
# if s==rev:
#     print("this is palindrome")
# else:
#     print("this is not palindrome")


# Write a Python program to find the frequency of each character in a string.





# s = input("Enter a string: ")
# result = ""
#
# for ch in s:
#     if 'a' <= ch <= 'z':
#         result += chr(ord(ch) - 32)
#     else:
#         result += ch
#
# print("Uppercase string:", result)

# s="apple"
# print(s[-3:-1])
#
#
# s="python"
# print(s[1:5])
#
# s="python"
# print(s,len(s))
#


# s=input("Enter a word: ")
# print(s[::-1])
#
# #concatenation
# s=input("Enter a word: ")
# b=input("enter the world")
# res=s+b
# print(res)

# text = "Hello world from Python"
#
# count = 0
# inside_word = False
#
# for ch in text:
#     if ch != ' ' and inside_word == False:
#         count += 1
#         inside_word = True
#     elif ch == ' ':
#         inside_word = False
#
# print("Number of words:", count)
# #
#

#
#s="helloworld!"
#print(s[:-1])


# Check Anagram Problem: Check if two strings are anagrams.
    #Input: "listen", "silent"
    #Expected Output: True# s=input("enter a 1st string:")
# s1=input("enter a 2nd string:")
# str=s+s1
# res=str[::-1]
# print(res)


# s="h e l l o"
# print(s[::-2])


#


#Find First Unique Character Problem: Find the first non-repeating character in a string.
 #   Input: "loveleetcode"
  #  Expected Output: "v"
#s = "loveleetcode"

#for i in s:
    # count = 0
    #
    # for j in s:
    #     if i == j:
    #         count += 1
    #
    # if count == 1:
    #     print(i)
    #     break

    #23 palindrom


#s= input("Enter a string: ")
# rev=(s[::-1])
# if s==rev:
#     print("this is palindrome")
# else:
#     print("this is not palindrome")


#24. Count Substring Occurrences Problem: Count how many times a substring appears in a string.
   # Input: "abababa", substring "aba"
    #Expected Output:
# s="python language"
# sub="lang"
# if sub in s:
#     print("present")
# else:
#     print("not present")

 #Title Case Except Stop Words Problem: Convert to title case but exclude stop words like "and", "the".
   # Input: "the lord of the rings"
    #Expected Output: "The Lord of the Rings"
# a=input("enter the word")
# s=a.upper()[0]+a[1.-1]
# print(s)

#s="123456"
#res=int(s)
#print(res)


# s="hello"
# print(type(s))
#
#
# list=[2,1,3,1]
# list.pop(3)
# print(list)


# for i in range(3):
#     for j in range(3):
#         print(i,j)

a=[1,2]
print(a * 3)


#

# Write a Python program to create a dictionary of 5 students and their marks. Display all
#keys and values.

# dt={"student1": 45, "student2": 55, "student3":75 }
# # dt1,dt2,dt3 = {"student": 45, "student2": 55, "student3":75 }
# # print(dt1)
# # print(dt2)
# # print(dt3)
# 
# for key,val in dt.items():
     #print(key, val)
