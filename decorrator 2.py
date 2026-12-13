# def greet():
#     print("hello world")
#
#
#
# def hello(func):
#     func()
#
# hello(greet)



def decorator(func):
    def wrapper():
        print("start of the method")
        func()
        print("end of the method")
    return wrapper

@decorator
def greet():
    print("Hello world")

def hello():
    print("hello")

k= decorator(greet)
greet()

