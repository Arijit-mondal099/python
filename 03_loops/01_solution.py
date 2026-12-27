# numbers = [1, -2, 3, -4, 5, 6, -7, -8, 9, 10]
# count = 0

# for n in numbers:
#     if n > 0:
#         count += 1

# print(f"Count of positive numbers: {count}")

fruits = ["apple", "babana", "orange"]

while (chose := input("Enter: ").lower().strip()) in fruits:
    print(f"{chose} exit in fruit")
else:
    print(f"You have chose {chose} but the fruit is not exit!")
