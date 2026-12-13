# #.   #WriteaPythonprogramtocreateasetof10numbersandprintallelementsusingaloop.
# #list
# # lt=[]
# # for i in range(1,11):
# #     # print(i)
# #     lt.append(i)
# # print(lt)
# #
# #
# #
# # nums = set()
# #
# # for i in range(1, 11):
# #     nums.add(i)
# # print(nums)
# #
# # #Write a Python program to find the union and intersection of two sets
# #
# # a = {"a", "b", "c"}
# # b = {"c", "d", "e"}
# # print("\n")
# # print(a | b)   # a+b
# # print(a & b)
# #
# #
# #
# #
# # # 12. #WriteaPythonprogramtoaddanewelementtoasetandremoveanexistingelement.
# #
# from pickletools import string1
#
# # st={"a","b","c"}
# # st.add("d")
# # st.remove("b")
# # print(st)
# #
# # #15. Write a Python program to count the number of elements in a set.
# # st={"a","b","c", "d"}
# # print(len(st))
# #
# #
# # #16 Write a Python program to convert a set in to a list and sort the elements.
# # st={1,2,3,4,5,6,7,8}
# # print(sorted(st))
# #
# #
# # #18. Write a Python program to find the common elements among three sets.
# #
# # st={1,2,3,4,5}
# # st2={4,5,6,7,8}
# # print(st&st2)
# # print(st|st2)
#
# #19Write a Python program to remove all elements from a set one by one using a loop.
# st={1,2,3,4,5,6,7,8}
# count=0
# while st:
#     removing=st.pop()
#     print(removing)
#     print("remaining element",st)
#     count+=1
#     print("set after all removing element,st")
#
# #20.Write a Python program to check if all elements of one set exist in another set.
# st={1,2,3,4,5,6,7,8}
# st2={7,8,9,10,11,12}
# print(st&st2)
#
#
# #21.Write a Python program to compare two sets and print which one is larger.
# # st1={1,2,3,4,5,6,7,8}
# # st2={8,9,10,11,12,13,14}
# # print(max(st1,st2))
# #
# #
# # x=(10,20)
# # print(x)
# #
# # #22Write a Python program to generate a set of even numbers up to n.c
# # n=int(input("enter the number"))
# # numset=set()
# # for i in range(2,n+1,2):
# #     count+=1
# #     numset.add(i)
# # print(numset)
# #
# #
# # #23. Write a Python program to remove random elements from a set until it becomes empty.
# # st={1,2,3,4,5,6,7,8}
# # count=0
# # while st:
# #     removing=st.pop()
# #     print(removing)
# #     print("remaining element",st)
# #    count+=1
#  #   print("set after all removing element,st")
#
#
#
#
#     #DICTIONARY
# #. Write a Python program to create a dictionary of 5 students and their marks. Display all
# #keys and values.
# #
# # dt={"student1":78,"student2":87,"student3":92,"student4":85,"student5":72}
# # for key,value in dt.items():
# #     print(key,value)
# #
# # #Write a Python program to add a new key-value pair and delete an existing key from a dictionary.
# #
# # dt={"student1":78,"student2":87,"student3":92,"student4":85,"student":72}
# # dt["class"]=12
# # del dt["student3"]
# # print(dt)
# # #12. Write a Python program to search for a specific key in a dictionary
# # dt={"student1":77,"student2":98}
# # #print(dt)
# # print(dt["student2"])
#
# #Write a Python program to count the total number of keys in a dictionary.
# #
# # dt={"student1":78,"student2":87,"student3":92,"student4":85,"student5":72}
# # print(len(dt))
# #
# #
# #
# #
# #
# #
# #
# # #Write a Python program to merge two dictionaries in to one.
# dt={"student1":78,"student2":87,"student3":92,"student4":85,"student5":72}
# dt2={"student6":84}
# dt3={**dt,**dt2}
# print(dt3)
#
#
#
# #15. Write a Python program to find the maximum and minimum value in a dictionary
# #of numbers.
# emp_data={"sal":[110000,20000,80000,300000]}
# print(min(emp_data["sal"]))
# print(max(emp_data["sal"]))
#
#
# #16Write a Python program to create a dictionary from two lists (one of keys and one of values).
# #dt={"name":"suresh","age":22,"dept":"it"}
# #lt=
#
# #18.Write a Python program to sort a dictionary by its keys.
# dt={"c":28,"b":25}
# dt2=dict(sorted(dt.items()))
# print(dt2)
#
#
# #19Write a Python program to sort a dictionary by its values.
# dt={"a":85,"b":87,"c":88}
# print(dt.values())
#
#
# #20Write a Python program to calculate the average of all values in a dictionary.
#
# dt={"a":80,"b":96,"c":68,}
# sum_val = 0
# for val in dt.values():
#     sum_val = sum_val + val
#
# print(sum_val//len(dt))
#
# #21Write a Python program to check if two dictionaries are equal.
# dt={"a":80, "b":85}
# dt2={"b":85,"a":86}
# if dt==dt2:
#     print("dictionary are eqauL")
# else:
#     print("not equal")
#
#
#
#
# #Write a Python program to convert a dictionary into a list of tuples .
# list1=[("a","b","c")]
# list2=[(82,97,75)]
# dt=dict(zip(list1,list2))
# print(dt)
#
# a = "10"
# b = 5
# print(a + str(b))
#
#
# x = 5
# x = "Hello"
# print(type(x))
#
#
# x = True
# y = 5
# print(x + y)

i=1
while i<=100:
    if i%2==0:
        print(i)
    i=i+1
i=1
while i<=100:
    if i%2!=0:
        print(i)
    i=i+1

i=1
while i<=10:
    print(3*i)
    i=i+1


for i in range(1,50):
     if i %2==0:
         print(i)


count=1
while count<=4:
    count+=1
    print(count)

print(10 & 12)









