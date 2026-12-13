from itertools import count

# lt = [("a","b","c"),(10,20,30)]
# key_1 =lt[0]
# val_2 =lt[1]
#
# list(key_1)
# list(val_2)
#
# count = 0
# dict = {}
#         for key in key_1
#             for  val in val_2:
#           if count < len(val_2):
#           dict[key] = val_2
# count += 1
# print(dict)
lst = [10,20,30,40,50]
n =int(input("enter a number"))
k = len(lst)
n = n % k
print(n)
