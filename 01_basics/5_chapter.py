# A set is an unordered, mutable collection of unique values
# Set don't has indexing set[0] we cannot do that

# Literal syntax (set with braces, not dict)
my_set = {1, 2, 3}

# From an iterable
my_set = set([1, 2, 2, 3])  # {1, 2, 3} - duplicates removed
my_set = set("hello")        # {'h', 'e', 'l', 'o'} - unique chars

# Empty set (note: {} is an empty dict, not an empty set)
empty = set()

s = {1, 2, 3}

# Add
s.add(4)           # {1, 2, 3, 4}
s.add(2)           # No change, 2 already exists

# Remove
s.remove(4)        # {1, 2, 3}  — raises KeyError if not found
s.discard(4)       # {1, 2, 3}  — no error if not found

# Membership test (fast)
print(2 in s)            # True
print(5 in s)            # False

a = {1, 2, 3}
b = {2, 3, 4}

# a | b              # Union: {1, 2, 3, 4}
# a & b              # Intersection: {2, 3}
# a - b              # Difference: {1}
# a ^ b              # Symmetric difference: {1, 4}

# Methods (same operations)
a.union(b)         # {1, 2, 3, 4}
a.intersection(b)  # {2, 3}
