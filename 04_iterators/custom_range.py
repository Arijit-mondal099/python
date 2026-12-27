class custom_range_iter:
    def __init__(self, iterable):
        self.iterable = iterable
        self.current = self.iterable.start
    
    # Return self don't create new
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current < self.iterable.end:
            value = self.current
            self.current += 1
            return value
        else:
            raise StopIteration

class custom_range:
    def __init__(self, start, end):
        self.start = start
        self.end = end
    
    # Return new iterator
    def __iter__(self):
        return custom_range_iter(self)

# for i in custom_range(0, 10):
#     print(i)

r = custom_range(1, 5)
r_iter = r.__iter__()
print(r_iter)

print(r_iter.__next__())
print(r_iter.__next__())
print(r_iter.__next__())
print(r_iter.__next__())
