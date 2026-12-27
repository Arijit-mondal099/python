# Linked list

class Node:
    def __init__(self, value):
        self.value = value
        self.next = None
        
class LinkedList:
    def __init__(self):
        self.head = None
        self.end_head = None
        self.length = 0
        
    def __str__(self):
        """User-friendly linked list representation"""
        if self.length == 0:
            return "Empty linked list"
        values = []
        current = self.head
        while current:
            values.append(str(current.value))
            current = current.next
        return " -> ".join(values)
        
    def __len__(self):
        """Define behavior of len() method"""
        return self.length
    
    def __getitem__(self, index):
        """Enable indexing obj[idx]"""
        if index < 0 or index >= self.length:
            raise IndexError("Index out of linked list range!")
        current = self.head
        for _ in range(index):
            current = current.next
        return current.value
    
    def __setitem__(self, index, value):
        """Enebale assigment obj[index] = value"""
        if index < 0 or index >= self.length:
            raise IndexError("Index out of linked list range!")
        current = self.head
        for _ in range(index):
            current = current.next
        current.value = value
        
    def __delitem__(self, index):
        """Enebale item deletion del obj[index]"""
        if index < 0 or index >= self.length:
            raise IndexError("Index out of linked list range!")
        if index == 0:
            self.head = self.head.next
        if self.length - 1 == index:
            current = self.head
            for _ in range(index - 1):
                current = current.next
            self.end_head = current
            self.end_head.next = None
        else:
            current = self.head
            for _ in range(index - 1):
                current = current.next
            new_next = current.next.next
            current.next.next = None
            current.next = new_next
        self.length -= 1
        
    def __contains__(self, value):
        """Enable in keyword behavior"""
        current = self.head
        while current:
            if current.value == value:
                return True
            current = current.next
        return False
    
    def append(self, value):
        """Add a new node into the end of the linked list"""
        new_node = Node(value)
        
        if not self.head:
            self.head = new_node
            self.end_head = new_node
        else:
            # current = self.head
            # while current.next:
            #     current = current.next
            # current.next = new_node
            current = self.end_head
            self.end_head = new_node
            current.next = self.end_head
        self.length += 1
        
ll = LinkedList()

ll.append(10)
ll.append(20)
ll.append(30)
ll.append(40)

print(ll)
print(len(ll))
print(ll[3])
ll[2] = 99
print(ll)
print(200 in ll)

ll.append(50)
print(ll)

del ll[4]
print(ll)

ll.append(99)
print(ll)

del ll[2]
print(ll)

print(ll.end_head.value)
print(ll.end_head.next)
