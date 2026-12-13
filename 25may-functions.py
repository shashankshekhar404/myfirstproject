
def addition():
    x = 10
    y = 58
    res = x + y
    print("addition of x and y", res)

def subtraction():
    a = 89
    b = 98
    s = a - b
    print("subtraction of x and y", s)


addition()
subtraction()
addition()


# types of function

# non return type (void type)
#
# &&
#
# return type function



def multiplication():
    x = 10
    y= 20
    z = x * y
    return z
#multiplication()
result = multiplication()
print("multiplication: ",result)


#funtion with parameter/ argument

def addition_with_argument(x,y):
    z = x + y
    return z

result1 = addition_with_argument(10,20)
result2 = addition_with_argument(34.5,56.9)
result3 = addition_with_argument(19,60)
result4 = addition_with_argument("rahul","mohan")
result5 = addition_with_argument(True,9)
print("addition with argument (result1): ",result1)
print("addition with argument: (result2)",result2)
print("addition with argument: (result3)",result3)
print("addition with argument: (result4)",result4)
print("addition with argument: (result5)",result5)
