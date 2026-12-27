def debug(func):
    def wrapper(*args, **kwargs):
        arg_values = ", ".join(arg for arg in args)
        kwarg_values = ", ".join(f"{k}={v}" for k, v in kwargs.items())
        print(f"{func.__name__} function called with args: {arg_values} and kwargs: {kwarg_values}")
    return wrapper

@debug
def sayhi():
    print("hi!")

@debug
def hello(name):
    print(f"hello {name}")

@debug
def greeting(*args, greet="hello"):
    for name in args:
        print(f"{greet} {name}")

sayhi()
hello("arijit")
greeting("arijit", "babai", "ananta", greet="hello buddy")
