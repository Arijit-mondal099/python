# Generator fun -> iterator
def gen_even_num():
    yield 2
    yield 4
    yield 6
    yield 8

even_num = gen_even_num()

# print(iter(even_num) is even_num) # True (both are iterator)

print(next(even_num))
print(next(even_num))
print(next(even_num))
print(next(even_num))
# print(next(even_num))

for n in gen_even_num():
    print(n)
