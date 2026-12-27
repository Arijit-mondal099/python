# Print the multiplication table for a given number up to 10, but skip the fifth iteration.

n = int(input("Enter val: "))

for i in range(1, 11):
    if i==5:
        continue
    print(f"{n} X {i} = {i*n}", end=", ")

print("\n")

table_of_two = [n * i for i in range(1, 11)]

print(table_of_two)
