# Custom enumerate method
def custom_enumerate(iterable, start=0):
    if not hasattr(iterable, "__iter__"):
        raise ValueError("Object is not iterable!")
    
    for val in iterable:
        yield start, val
        start += 1

fruits = ["apple", "babana", "mango", "orange"]

# for fruit in fruits:
#     print(f"The {fruit}")

# for i in range(len(fruits)):
#     print(f"{i}. The {fruits[i]}")

enumerate_fruits = enumerate(fruits, start=1)
enumerate_fruits = custom_enumerate(fruits, start=1)

for idx, fruit in enumerate_fruits:
    print(f"{idx}. The {fruit}")
