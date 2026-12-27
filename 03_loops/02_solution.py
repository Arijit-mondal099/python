n = int(input("Enter a range: "))
sum = 0

for i in range(n+1):
    if i % 2 == 0:
        sum += i

print(f"The first {n} even numbers sum is {sum}")
