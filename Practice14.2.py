class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None


    def append(self, data):
        new_node = Node(data)

        if self.head is None:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node

    
    def pop(self):
        if self.head is None:
            return None

        if self.head.next is None:
            value = self.head.data
            self.head = None
            return value

        current = self.head
        while current.next.next:
            current = current.next

        value = current.next.data
        current.next = None
        return value

    
    def to_list(self):
        result = []
        current = self.head

        while current:
            result.append(current.data)
            current = current.next

        return result

    
    def __str__(self):
        return str(self.to_list())

    
    def __len__(self):
        return len(self.to_list())


list = LinkedList()

list.append(55)
list.append(21)
list.append(38)

print("list:", list)
print("amount:", len(list))

list.pop()

print("after deleting:", list)
