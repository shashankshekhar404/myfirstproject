#Write a Python program to find the sum of all elements in a tuple using a loop
tup=(1,2,3,4,5)
# count=0
# for i in tup:
#     count=count+i
# print("sum of tup",count)
#

numbers = [10, 20, 4, 45, 99]

# largest = numbers[0]
# second_largest = numbers[0]
#
# # Find the largest number
# for num in numbers:
#     if num > largest:
#         largest = num
#
# # Find the second largest number
# for num in numbers:
#     if num > second_largest and num != largest:
#         second_largest = num
#
# print("Second largest number is:", second_largest)


#. Count occurrences

  # Input: list = [1, 2, 3, 2, 2, 4], element = 2

  # Output: 3

# list=[1,2,3,2,2,4]
# count=0
# element=0
# for i in list:
#       if i==element:
#           count+=1
#   print(i)

#  largest num findInput: [10, 25, 5, 40, 15]

  # Output: 40

input=[10,20,40,15]
print(max(input))
#remove  Input: [1, 2, 2, 3, 4, 4, 5]

   #Output: [1, 2, 3, 4, 5]
input=[1, 2, 2, 3, 4, 4, 5]
input.remove(2)
print(input)


#6. Merge and sort the given lists

#Input: list = [1, 2, 3],  list2 = [5,4]

#Output: [1,2,3,4,5]

list=[1, 2, 3]
list2=[5,4]
merge=list+list2
merge.sort()
print(merge)



















