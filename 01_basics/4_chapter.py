# List

l = [1, 2, 3, 4]

# List is mutable
# We can add and remove values

l.append(5)
l.insert(3, 99)

print(l)

l.pop()
l.pop(2)

print(l)

# Operator overloading
n = [1,2,3]
m = [3,2,1]
k = n + m # [1,2,3,3,2,1]
j = n.__add__(m) # same as '+'

x = n * 3
y = n.__mul__(3)
print(y) # [1, 2, 3, 1, 2, 3, 1, 2, 3]
