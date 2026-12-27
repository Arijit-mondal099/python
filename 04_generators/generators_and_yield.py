"""
A generator function is a function that returns an iterator using the yield keyword instead of return. Each time you call 'yield', the function pauses and returns a value. When you ask for the next value, the function resumes from where it left off.

Generator fun return generator object/iterator
"""

def gen_fun():
    yield "one"
    yield "two"
    yield "three"
    yield "four"
    yield "five"

# <generator object gen_fun at 0x0000020BAC8E53C0>
values = gen_fun()

# print(values.__next__())
# print(values.__next__())
# print(values.__next__())

# Custom range function using generator
def custom_range(start = 0, end = 0, step = 1):
    curr = start
    while curr < end:
        yield curr
        curr += step

# for i in custom_range(0, 10, 2):
#     print(i)

nums = custom_range(1, 10, 3)

print(nums.__next__())
print(nums.__next__())
print(nums.__next__())
print(nums.__next__())
