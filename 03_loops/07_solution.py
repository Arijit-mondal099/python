# n = int(input("Enter num in between 1-10: "))

# while n < 1 or n > 10:
#     n = int(input("Please enter valid num between 1-10: "))

while True:
    n = int(input("Enter num in between 1-10: "))
    if 1 <= n <= 10:
        break
