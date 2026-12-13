# s="python world"
# print(s[7])
# print(s[0:7])
#
#
# s="python"
# print(s[0])
#
# a= "python"
# b= "world "
# res=a+b
# print(res,"")
#
# s= "python"
# print(s,len(s))
#
# #Write a Python program to accept a string from the user and display it in reverse order.
 #a=input("enter the word")
 #reverese=a[::-1]
#print(reverese)


#Write a Python program to count the number of vowels and consonants in a given string.
# s=input("enter the word")
# vowels = "aeiou AEIOU"
# vowel_count=0
# consonants=0
# for letter in s:
#     if letter in vowels:
#         vowel_count += 1
#         consonants += 1
#         print("vowel")
#     else:
#         vowel_count -= 1
        #print("consonant")

#Write a Python program to check whether a given string is a palindrome or not.
# number=int(input("Enter a number: "))
# palindrome(number)
#
# while number != 0:
#    if number % 10 == palindrom:


      #Write a Python program to replace all spaces in a string with hyphens (-).

#s = input("Enter a string: ")
#t = s.replace(" ", "-")
#print("Modified string:", t)

#Write a Python program to convert all lowercase letters in a string to uppercase without
#using built-in functions.
# lower = "abcdefghijklmnopqrstuvwxyz"
# upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
#
# string = input("Enter a string: ")
#
# result = ""
#
# for ch in string:
#     found = False
#
#     for i in range(len(lower)):
#         if ch == lower[i]:
#             result = result + upper[i]
#             found = True
#             break

   # if not found:
        #result = result + ch
#print("Converted string:", result)

#Write a Python program to count the number of words in a sentence.
#s= "python"
#print(s,len(s))

# #17.Write a Python program to check whether a substring exists in a given string.
# s= input("Enter the word: ")
# substring = input("Enter the substring to search: ")
# if substring in s:
#     print("Substring found!")
# else:
#     print("Substring not found.")


#Write a Python program to remove all special characters from a string.


# string = input("Enter a string: ")
#
# result = ""
#
# for ch in string:
#     if ch.isalnum() or ch == " ":
#         result += ch
#
# print("String after removing special characters:")
# print(result)

#Write a Python program to split a sentence into words and print each word on a new line.
s=input("Enter a word: ")
word= s.split()
print(word)
