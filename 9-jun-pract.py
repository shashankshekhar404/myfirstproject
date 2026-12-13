# Write a Python program that accepts a string from the user and performs the following tasks:
#
# Determine the total number of vowels present in the string.
# Create a new string that contains the characters of the original string in reverse order.
# Check whether the original string and the reversed string are identical.
# Display:
# The number of vowels.
# The reversed string.
# A message indicating whether the string is a palindrome or not.

# Example 1
#
# Input:
#
# madam
#
# Output:

# Number of vowels: 2
# Reversed string: madam
# Palindrome
# class StringOpr:
#     def __init__(self, s):
#         self.s = s
#         self.rev = ""
#
#     def find_vowel(self):
#         count = 0
#         vo = "aeiouAEIOU"
#
#         for ch in self.s:
#             if ch in vo:
#                 count += 1
#
#         return count
#
#     def reverse_word(self):
#         self.rev = self.s[::-1]
#         print("Reversed word:", self.rev)
#
#     def is_palindrome(self):
#         if self.rev == self.s:
#             print("Palindrome")
#         else:
#             print("Not Palindrome")
#
#
# # Driver code
# s = input("Enter a word: ")
#
# obj = StringOpr(s)
#
# print("Vowel count:", obj.find_vowel())
# obj.reverse_word()
# obj.is_palindrome()



#Sum of Digits

# n=456
# leng=len(str(n))
# sum1=0
# for i in range(leng):
#     r=n%10
#     sum1=sum1+r
#     n=n//10
# print(sum1)
#
# n=87
# sum=0
# st=str(n)
# for i in st:
#     sum = sum + int(i)
# print (sum)

rating=95
if rating > 95:
    print("kylian mbape")
elif rating <95:
    print("neymar")

elif rating== 100:
    print("lionell messi")
else:
    print("cristiano ronaldo")




