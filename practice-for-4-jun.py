#Print A to Z alternate
# a,c,e,g
# st = "abcdefghijklmnopqrstuvwxyz"
# for i in range(len(st)):
#     if i % 2 == 0:
#         print(st[i])


#Sum of Even Numbers


# sum =0
#
# sum = sum + i;
#
# sum = 0+2 = 2
# sum = 2 + 4 = 6
# sum = 6 + 6 = 12
# sum = 12 + 8 = 20
#

#add only  even number
n=20
s=0
for i in range(1,n+1):
    if i % 2==0:
        s = s+i
print("sum= ",s)

# Fibonacci series
# 0,1,1,2,3,5,8,13,@

n=10
a = 0
b = 1

for i in range(10):
    print(a)
    c = a + b
    a = b
    b = c








