
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


def next_to_largest(head):
    temp = head
    largest = head

    
    while temp:
        if temp.data > largest.data:
            largest = temp
        temp = temp.next

    if largest.next:
        return largest.next.data
    else:
        return None



head = Node(10)
head.next = Node(3)
head.next.next = Node(25)
head.next.next.next = Node(7)
head.next.next.next.next = Node(9)

print(next_to_largest(head))

