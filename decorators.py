


 #write a program that prints"function execution started before" calling a function

def function_execution(func):
    def wrapper(*args,**kwargs):
        print("function execution started")
        res =func(*args,**kwargs)
        return res

    return wrapper

@function_execution
def executing():
    print("executing")

executing()


#create a decorator function thats prints execution completed after the function finishes.

def execution_completed(func):
    def wrapper(*args,**kwargs):
        res=func(*args, **kwargs)
        print("execution completed")
        return res

    return wrapper

@execution_completed
def execution():
    print("execution")

execution()


#create a decorators function that how many times a function is called

def calling_function(func):
     count=0
     def wrapper(*args,**kwargs):
         nonlocal count
         count+=1
         res = func(*args,**kwargs)
         print("calling function",count)
         return res
     return wrapper

@calling_function
def great():
    print("hello_decorator")
great()
great()
great()





#write a decorator that checks if input number is positive before execution

def num_function(func):
    def wrapper(*args,**kwargs):
        num = int(input("enter the number"))
        if num > 0:
                print("number is positive")
        else:
                print("number is negative")
        res=func(*args, **kwargs)
        return res

    return wrapper


@num_function
def greet():
    print("number")

greet()



#implement a decorator  that measure execution time of a function.
import  time
def measure_func(func):
    def wrapper(*args,**kwargs):
        st=time.time()
        res=func(*args,**kwargs)
        ed=time.time()
        return res
    return wrapper


@measure_func
def display():
    for i in range(10):
        pass
    print("measure_funct")

display()

# write a decorator that repeats afunction execution 3 times

def repeat_function(func):
    def wrapper(*args, **kwargs):
        res=func(*args, **kwargs)
        print("repetative function")

        return res
    return wrapper


@repeat_function
def display():
    for  i in range(5):
        print("display",i)

display()



#implement  a caching decorator for fibonacci series calculation
def fibonacci(func):
    def wrapper(*args, **kwargs):
        res=func(*args,**kwargs)
        print("fibonacciseries")
        return res
    return wrapper

@fibonacci
def display():
    n=7
    a=0
    b=1

    for i in range(n):
        print(a)
        c=a+b
        a=b
        b=c

display()



#write a decorator that takes an argument "debug" and prints debug info.

def debug_decorator(debug):

    def decorator(func):

        def wrapper(*args, **kwargs):

            if debug:
                print(f"Calling function: {func.__name__}")
                print(f"Arguments: {args}")
                print(f"Keyword arguments: {kwargs}")

            result = func(*args, **kwargs)

            if debug:
                print(f"Returned value: {result}")

            return result

        return wrapper

    return decorator


@debug_decorator(True)


#write a decorator thats blocks a function from  running if user is not admin:

def user_admin(func):
    user=1
    admin=2

    def wrapper(*args,**kwargs):
        res=func(*args,**kwargs)
        if user== admin:
            print("user iz admin")

        else:
            print("blocks the user")
            return res
    return wrapper


@user_admin

def user():
    print("userverified")

user()












