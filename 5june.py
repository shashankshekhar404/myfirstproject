#Palindrome Check Problem: Check if a string is a palindrome.
   #Input: "racecar"
   #Expected Output: True
from ctypes import pythonapi


def is_palindrome(text):
    return text==text[::-1]

word="racecar"


print(is_palindrome(word))



# Count Vowels Problem: Count the number of vowels in a string.
  # Input: "apple"
   #Expected Output:

st="apple"
vo="aeiouAEIOU"
count=0
for ch in st:
    if ch in "aeiouAEIOU":
        count+=1
print(count)


#To Uppercase Problem: Convert a string to uppercase.
   #Input: "hello"
   #Expected Output: "HELLO"

st="hello"
res=st.upper()
print(res)


#Remove Spaces Problem: Remove all spaces from the string.
  # Input: "h e l l o"
   #Expected Output: "hello"

st="h e l l o"
res=st.replace(" ","")

print(res)


#String Length Problem: Return the length of the string.
  #  Input: "Python"
   # Expected Output: 6

st="python"
res=len(st)
print(res)


#Last Character Problem: Return the last character of a string.
   #Input: "Python"
  # Expected Output: "n"

st="python"
res=st[-1]
print(res)


#Remove First and Last Character
    #Problem: Remove the first and last character from a string.
    #Input: "Python"
    #Expected Output: "ytho"
st="python"
res=st[1:6-1]
print(res)

# Count Occurrences of Character Problem: Count occurrences of a specific character.
   # Input: "banana", char 'a'
    #Expected Output: 3


st="banana"
char="a"
count=0
for ch  in st:
    if ch==char:
       count+=1
print(count)



#Replace Character Problem: Replace all occurrences of a character with another.
    #Input: "apple", replace 'p' with 'b'
    #Expected Output: "abble"

st="apple"
res=st.replace("p","b")
print(res)


# Check if String Contains Substring Problem: Check if a string contains a given substring.
   # Input: "hello world", substring "world" Expected
    #Output: True


#Swap First and Last Characters Problem: Swap the first and last characters in a string.
    #Input: "hello" Expected
    #Output: "oellh"
st="hello"
if len(st)>1:
    res=st[-1]+st[1:-1]+st[0]
else:
    res=st
print(res)

#Concatenate Strings Problem: Concatenate two strings.
    #Input: "hello", " world" Expected
   # Output: "hello world" .

st="hello"
st2="world"
res=st+st2
print(res)

#Count  the number of words
#string.
#Input: "Hello world from Python"
#Expected
#Output: 4


st="hello world from python"
res=st.split()
print("number of words", len(res))


#Reverse Each Word Problem: Reverse each word in the string separately.
    #Input: "hello world" Expected
    #Output: "olleh dlrow"

st="hello world"
res=st[::-1]
print(res)


#Title Case Conversion Problem: Convert string to title case.
     #Input: "hello world"
     #Expected Output: "Hello World"
st="hello world"
res=st.upper()
print(res)


#Remove Punctuation Problem: Remove punctuation characters from a string.
    #Input: "Hello, world!"
    #Expected Output: "Hello world"

st="hello world!"
res=st[0:12-1]
print(res)


#Convert Snake Case to Camel Case Problem: Convert "hello_world" to "helloWorld".
 #    Input: "hello_world"
  #   Expected Output: "helloWorld"



  # Scramble String Problem: Check if one string is a scrambled string of another.
    #Input: "great", "rgeat"
    #Expected Output: True

s1="great"
s2="rgeat"
if sorted(s1) == sorted(s2):
    print("true")
else:
    print("false")
#Longest Awesome Substring Problem: Longest substring that can be rearranged to palindrome.
    #Input: "3242415"
    #Expected Output: Length of substring


    #Write a Python program to generate a set of even numbers up to n
n=100
for i in range(1,n):
    if i % 2==0:
        print(i)

#Write a Python program to create an array of integers and display its elements.
#.

arr=[10,20,30,40]
print(arr[0],arr[1])


#Write a Python program to find the sum and average of elements in an array.
arr=[10,20,30,40,50]
res=(sum(arr))
print(res/len(arr))



#Write a Python program to perform a shallow copy of a list and show the changes.




