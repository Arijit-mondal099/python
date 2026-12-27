"""
Iteration = the action of going through elements one by one
Iterable = a container object that can be iterated (has __iter__())
Iterator = a cursor object that does the iterating (has __iter__() and __next__())

Analogy: A book (iterable) contains pages. A bookmark (iterator) tracks your position in the book. Reading (iteration) is the act of going through pages one by one.

We can generate iterator object for an iterable using iter/__iter__ method
Using that iterator we can do iteration over the that iterable object using next/__next__ method

iterable = a container that has data
iterator = a poiter that move one by one throw that container data
"""


"""
I have a question, How can we loop with same for loop with all data types?
How python know this is an list, dict, set, tuple... object?

1. Python create iterator object for the iterable object
2. Python fetch the type of the iterator object (python create diff types of iterator object for diff iterable object)
3. Python go throw the iterable object using next/__next__ method (iteration)
4. Python know

t = (1,2,3)
l = [1,2,3]
s = {1,2,3}
r = range(0, 10)
d = {'a':1,'b':2,'c':3}

t_iterator = t.__iter__()
l_iterator = l.__iter__()
s_iterator = s.__iter__()
r_iterator = r.__iter__()
d_iterator = d.__iter__()

t_iterator = <tuple_iterator object at 0x000001B17FF68220>
l_iterator = <list_iterator object at 0x000001B17FFBD9F0>
s_iterator = <set_iterator object at 0x000001B1007445C0>
r_iterator = <range_iterator object at 0x000001B1001CC370>
d_iterator = <dict_keyiterator object at 0x000001B10075BC90>
"""

# iterable/container
container = [1, 2, 3, 4, 5]

# iterator/pointer
iterator = iter(container)

# print(next(iterator)) # 1
# print(next(iterator)) # 2
# print(next(iterator)) # 3
# print(next(iterator)) # 4
# print(next(iterator)) # 5
# print(next(iterator)) # Error - StopIteration

# Python's for loop uses this iter() protocol internally
for item in [1, 2, 3]:
    print(item)

# What Python actually does:
iterator = container.__iter__()    # Step 1: Convert to iterator
while True:
    try:
        item = iterator.__next__() # Step 2: Get next item
        print(item)
    except StopIteration:          # Step 3: Catch the "done" signal
        break
    
# When you call iter() on an iterator, it returns it-self the same object.
l = [1, 2, 3, 4]

iterator = iter(l)        # Create iterator from iterable
iterator_2 = iter(iterator)  # Call iter() on the iterator

print(iterator is iterator_2)  # True (same object)
print(id(iterator))            # 0x000001B17FFBCF40
print(id(iterator_2))          # 0x000001B17FFBCF40 (identical)
