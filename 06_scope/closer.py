# Closer in python
# A closer return binded fun with his lexcical scope

def fun1(n):
    def fun2(x):
        return x ** n
    return fun2

print(fun1(2)(3))
