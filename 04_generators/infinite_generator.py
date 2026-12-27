def infinite_nums():
    n = 0
    while True:
        yield n
        n += 1

# Generator object/iterator
numbers = infinite_nums()
print(numbers.__iter__() is numbers) # True

# New generator object with isolated memeory
nums = infinite_nums()

print(id(numbers)) # 1595439076288
print(id(nums)) # 1595439078208

print(numbers.__next__())
print(numbers.__next__())
print(numbers.__next__())
print(numbers.__next__())
print(numbers.__next__())

print(nums.__next__())
print(nums.__next__())
print(nums.__next__())

# Cleanup the genertor
numbers.close()
nums.close()
