n = 5
i = 1
ans = 1

while i < n+1:
    ans *= i
    i += 1

print(ans)

# Recursive fact calculation
def fact(n):
    if n == 0 or n == 1:
        return n
    return n * fact(n-1)

print(fact(4))
