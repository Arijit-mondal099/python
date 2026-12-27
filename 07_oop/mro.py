class A:
    label = "Hello from A"
    
class B(A):
    # label = "Hello from B"
    pass
    
class C(A):
    # label = "Hello from C"
    pass

class D(B, C):
    # label = "Hello from D"
    pass

obj = D()
print(obj.label)
# Order of Method Resolution Order (search order) 
# (<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>)
print(D.__mro__)
