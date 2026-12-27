

def fact(n):
    if n == 1 or n == 0:
        return n
    return n * fact(n-1)

def fib(n):
    if n <= 1: 
        return n
    return fib(n-1) + fib(n-2)

print(fact(5))
print(fib(10))
