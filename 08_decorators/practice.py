"""
A decorator is a function that wraps another function to modify its behavior without changing the function itself.
"""
from functools import wraps


def my_decorator(func):
    @wraps(func) # Copies metadata from func to wrapper
    def wrapper():
        print(f"Before the {func.__name__} called")
        func()
        print(f"After the {func.__name__} called")
    return wrapper

"""
How it's works
1. Define the say_hello func
2. Pass say_hello func in to my_decorator
3. Assign returned wrapper func to the say_hello
4. Now say_hello refers to the wrapper func not the original one (say_hello)
"""

@my_decorator
def say_hello():
    """greeting someone"""
    print("hello buddy! how are you?")
    
# Normal func call
# say_hello()

# Func call with decorator
# decorator_wrapper_func = my_decorator(say_hello)
# decorator_wrapper_func()

# The @ Syntax
# Python provides syntactic sugar with the @ symbol (The @ is just shorthand)
say_hello()
# This is equivalent to: say_hello = my_decorator(say_hello)

print(say_hello.__name__) # wrapper
print(say_hello.__doc__) # None (The wrapper function lost the original function's metadata)

# Decorators with Configuration

def repeat(times):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            runs = []
            for _ in range(times):
                runs.append(func(*args, *kwargs))
            return runs
        return wrapper
    return decorator

@repeat(10)
def add(x, y):
    return x + y

print(add(1, 2))
