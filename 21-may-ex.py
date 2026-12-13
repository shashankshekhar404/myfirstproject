n=5
for row in range(n):
    for col in range(n):
        if row == 1 and col == 2:
            print("  ", end="")
        else:
            print("* ", end="")
    print()


# for i in range(10, 0 , -1):
#         print(i)

# #
# row=5
# for i in range(row, 0 , -1):
#     # for j in range(i):
#     #     print( "* ",end=" ")
#     # print()

#Write a Python function to check whether a number is prime or not.

d=int(input("enter a number"))
count=0
for i in count:
    if i%2==0:
        count+=1
        print("even")
    else:
        print("odd")
