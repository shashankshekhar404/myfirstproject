#Write a Python program to search for a specific key in a dictionary.

d={"name":"rohan", "age":22}
res=d.get("age")
print(res)


#Write a Python program to count the total number of keys in a dictionary.
d={"name":"Sohan", "age":25 ,"dept":"IT"}
res=len(d)
print(res)


#Write a Python program to merge two dictionaries in to one.

d1={"a":2,"b":5}
d2={"c":8,  "d":10}
d1.update(d2)
print(d1)


#. Write a Python program to find the maximum and minimum value in a dictionary

d={"a":8,"B":9,"C":15}
res=max(d.values())
print(res)


print(min(d.values()))

#Given 2 int arrays, a and b, each length 3, return a new array length 2 containing their middle elements.


#middle_way([1, 2, 3], [4, 5, 6]) → [2, 5]
#middle_way([7, 7, 7], [3, 8, 0]) → [7, 8]
#middle_way([5, 2, 9], [1, 4, 5]) → [2, 4]
#def middle_way(a, b):

def extra_end(str):
  res=str[::-1]
  return res
