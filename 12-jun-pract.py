# 2. Find Largest Number
#
# Find the largest number in a list without using max().
#
# nums = [45, 12, 89, 34, 67]
#
# Expected Output:
#
# 89


# nums = [45, 12, 89, 345, 67]
# largest_num= nums[0]
# for i in nums:
#     if i+1> largest_num:
#         largest_num = i
#         print("lar",largest_num)
#         print("i",i)
#     print("out")
#     print("lar", largest_num)
#     print("i", i)
# print(largest_num)

# Count Positive and Negative Numbers
#
# Given a list, count how many positive and negative numbers it contains.
#
nums = [5, -2, 8, -7, 0, 3, -1]
#
# Expected Output:
#
# Positive: 3
# Negative: 3
#
# p_count=0
# n_count=0
# for i in nums:
#     if i >= 0:
#         p_count+=1
#     else:
#         n_count+=1
#
# print("positive ",p_count)
# print("negative ",n_count)

#Write a Python program to calculate the average of all values in a dictionary.


d={"a":4,"b":5, "c":  7}
sum_value=0
for key,value in d.items():
    sum_value+=value

average=sum_value/len(d)
print("average ",average)

#Write a Python program to reverse a dictionary (swap keys and values).

d={"a":20 ,"b":60,"c":80 ,"d":60}

reverse_dict={}
for key,value in d.items():
     reverse_dict[value]=key

print(reverse_dict)

#. Write a Python program to sort a dictionary by its keys.
d={"a":10, "b":50, "c":85,"d": 66}
res=dict(sorted(d.items()))
print(res)


#Write a Python program to merge two dictionaries in to one.

d1={"a":56,"b":58}
d2={"c":25, "d":45}
d1.update(d2)
print(d1)



print(10 or 0 and 5)


class A:
     def meth_a(self):
         return "from the class a"

class B:
    def meth_b(self):
        return "from the class b"

class C(A,B):
     def meth_c(self):
         return "from class the c"
obj=C()
print(obj.meth_c())
print(obj.meth_a())
print(obj.meth_b())


# #7.2.9 Write a program for weekend/weekday
# planning: If weekday → Go to office
# If weekend → Choose:
# 7.2.9.1 Party → House / Outdoor
# 7.2.9.2 Trip → Local / Outstation
# 7.2.9.3 Movie → Theatre / OTT


signal=input("enter the signal")
color= "red,yellow , green"
if signal =="red":
     print("stop")

elif signal== "yellow":
    print("wait")


elif signal== "green":
    print("go")

else:
    print("invalid signal")

#
# 7.2.11 Write a program for electricity bill
# calculation: Units ≤ 100 → ₹5 per unit
# Units ≤ 300 → ₹7 per unit
# # Above 300 → ₹10 per unit



unit=int(input("enter the units"))

if unit<= 100:
    print("5per unit")

elif unit<=300:
    print("5 per unit")

elif unit >=300:
    print("10 per unit")


else:
    print("invalid unit")

#
# Write a program to check
# discount eligibility: If purchase ≥ 5000 → 20%
# discount
# If purchase ≥ 2000 → 10% discount
# Else → No discount


amount=int(input("enter the amount" ))

if amount>=5000:
    print("cx have 20% discount")

elif amount >=2000:
    print("cx have 10% discount")

else:
    print("no discount")

#Write a Python program to print the multiplication table of a given number (up to 10).

#n=int(input("enter the given number "))

