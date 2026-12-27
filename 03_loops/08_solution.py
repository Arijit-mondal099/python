n = int(input("Enter n: "))
ans = True

if n > 1:
    for i in range(2, n):
        if n % i == 0:
            ans = False
            break
else:
    ans = False

print(ans)
