class Node :
    def __init__(self, data):
        self.data = data
        self.next = None 
        # this is to initialize the node with data and set the next pointer to None
first = Node(1)
second = Node(2)
first.next = second

print( first.data) # 1
print( first.next.data) # 2

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Create nodes
head = Node(10)
head.next = Node(20)
head.next.next = Node(30)

# Traverse
temp = head
while temp:
    print(temp.data, end=" -> ")
    temp = temp.next
print("None")


class Linkedlist:
    def __init__(self):
        self.head = None

    def append(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        last_node = self.head
        while last_node.next:
            last_node = last_node.next
        last_node.next = new_node

    def prepend(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def remove(self,data):
        current=self.head
        if current is None:
            print("List is empty")
            return
        if current.data==data:
            print("the head is the one to be delate")
            self.head = current.next
            return
        prev = None
        while current and current.data != data:
            prev = current
            current = current.next
        if current is None:
            print("data not found in the list")
            return      
        prev.next = current.next
        print("Node deleted")
        return


    def traverse(self):
        current_node = self.head
        while current_node:
            print(current_node.data, end=" -> ")
            current_node = current_node.next
        print("None")

print("Linked List:")
my_list= Linkedlist()
my_list.append(1)
my_list.append(2)
my_list.append(3)
my_list.prepend(0)
my_list.traverse()