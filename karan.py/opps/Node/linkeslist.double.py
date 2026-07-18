class Node: 
    def __init__(self, data):
        self.data = data #this is to initialize the data of the node
        self.next = None #this is to initialize the next pointer of the node to None
        self.prev = None #this is to initialize the prev pointer of the node to None


class DoublyLinkedList:
    def __init__(self):
        self.head = None #this is to initialize the head pointer to None

    def append(self, data):
        new_node = Node(data) #this is to create a new node with the given data

        if self.head is None:
            self.head = new_node #this is to set the head pointer to the new node if the list is empty
            return
        
        last_node = self.head #this is to set the last_node pointer to the head of the list
        while last_node.next:
            last_node = last_node.next #this is to traverse the list until the last node is reached
        last_node.next = new_node #this is to set the next pointer of the last node
        new_node.prev = last_node #this is to set the prev pointer of the new node to the last node

    def traverse_forward(self):
        print("Forward traversal:")
        current = self.head #this is to set the current pointer to the head of the list
        while current:
            print(current.data, end=" -> ") #this is to print the data of the current node
            current = current.next #this is to set the current pointer to the next node in the list
        print("None") #this is to print None at the end of the list

    def traverse_backward(self):
        print("Backward traversal:")
        if self.head is None:
            print("List is empty")
            return

        current = self.head
        while current.next:
            current = current.next

        while current:
            print(current.data, end=" -> ")
            current = current.prev
        print("None")

print("Doubly Linked List:")
dll = DoublyLinkedList()
dll.append(1)
dll.append(2)
dll.append(3)
dll.traverse_forward()
dll.traverse_backward()