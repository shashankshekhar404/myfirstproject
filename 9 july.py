

def decorator(func):
      def wrapper():
          print("a","b")
          func()
          print("c","d")

      return wrapper


def hello():
    print("hello")


hello= decorator(hello)

hello()




def decorator(func):
    def wrapper(a,b):
        print("adding the number")
        res= func(a,b)
        print("addition completed")
        return res
    return wrapper

@decorator
def add(a,b):
    return a+b
print(add(70,10))



#fibonacci series

n=7
a=0
b=1

for i in range(n):
    print(a)
    c=a+b
    a=b
    b=c

def decorator(func):
    def wrapper():
        print("function executed started")
        func()
        print("function execution ended")

    return wrapper

def world():
    print("world")

world= decorator(world)
world()


# def retry(max_attempts=3, delay=1):
#     """Decorator factory: retries a function on failure."""
#
#     # Level 2: The actual decorator (takes function)
#     def decorator(func):
#
#         # Level 3: The wrapper (takes *args/**kwargs)
#
#         def wrapper(*args, **kwargs):
#             last_exception = None
#             for attempt in range(1, max_attempts + 1):
#                 try:
#                     result = func(*args, **kwargs)
#                     if attempt > 1:
#                         print(f"  ✅ {func.__name__} succeeded on attempt {attempt}")
#                     return result
#                 except Exception as e:
#                     last_exception = e
#                     print(f"  ⚠️ {func.__name__} failed (attempt {attempt}/{max_attempts}): {e}")
#                     if attempt < max_attempts:
#                     time.sleep(delay * 0.01)  # Shortened for demo
#             raise last_exception
#
#         return wrapper
#     return decorator
#
# # Usage: @retry(max_attempts=3) — note the parentheses!
# import random
#
# @retry(max_attempts=3, delay=1)
# def fetch_data_from_api():
#     """Simulates an unreliable API call."""
#     if random.random() < 0.6:    # 60% failure rate
#         raise ConnectionError("API server not responding")
#     return {"status": "ok", "data": [1, 2, 3]}
#
# print("  Calling unreliable API with @retry(max_attempts=3):")
# try:
#     result = fetch_data_from_api()
#     print(f"  Result: {result}")
# except ConnectionError as e:
#     print(f"  ❌ All attempts exhausted: {e}")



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

# write a program that prints"function execution started before" calling a function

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


#create a decorator that many times a function is called

# def calling_function(func):
#     def wrapper(*args, **kwargs):
#         nonlocal count
#         count+=1
#         print("function is calling")
#         res=func(*args, **kwargs)
#         return res
#     return wrapper
#
# @calling_function
# def calling():
#     print("calling")
# calling()
# calling()


















