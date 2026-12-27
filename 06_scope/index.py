# Global scpoe
# Python uses LEGB scope resolution, when looking up a variable, Python searches in order
# Local -> Enclosing -> Global -> Built-in

username = "arijitm717"

def fun():
    # function/local scope
    global username
    username = "xxxxx"
    print(id(username))

# print(id(username))
# print(username)
# fun()

def outer():
    val = 10
    def inner():
        nonlocal val # Tell Python: "val" refers to enclosing scope
        val = val + 10
        print(val)
    inner()

# outer()

# In python if blocks don't treat as scope
# Only treat as conditionals
if True:
    x = 10

# We can access
# print(x)

def my_fun(y):
    global x
    x += 10

x = 10
my_fun(x)
print(x) # 20
