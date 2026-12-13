#write a generators that yields number from 1 to 5.
def number():
     for i in range(1,6):
         yield i
g=number()
for num in g:
     print(num)




#create a generator  thats yields all even number up to n:
n=20
def number():
    for  i in range(1,n):
        if i %2==0:
            yield i
g=number()
for num in g:
    print(num)

#Write a generator that yields squares of numbers from 1 to N.


n=10

def number():
    for i in range(1,n):
        yield i*i
g=number()
for num in g:
    print(num)


#Build a generator that yields characters of a string one by one.
st="hello world"
def string():
    for i in st:
        yield i

g= string()
for ch in g:
    print(ch)



#Write a normal function that returns a list of numbers and compare it with a generator.

#
# def lists(li):
#     for i in range(len(li)):
#         print(i)
#
# g=lists([10,20,30,50,70])
# for i in range(g):
#     print(i)


def get_numbers():
    numbers = []

    for i in range(1, 6):
        numbers.append(i)

    return numbers


result = get_numbers()

print(result)


#Create a generator expression for cubes of numbers from 1 to 10.

def cubes():
    for i in range(1,10):
        yield i**3

k= cubes()

for num in k:
    print(num)