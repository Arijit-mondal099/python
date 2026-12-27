class Node:
    def __init__(self, value):
        self.value = value
        self.next = None

ll1 = Node(10)
ll2 = Node(20)
ll1.next = ll2
ll3 = Node(30)
ll2.next = ll3
ll4 = Node(40)
ll3.next = ll4

head = ll1
while head:
    print(head.value)
    head = head.next
