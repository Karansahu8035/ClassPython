class Node:
    def __init__(self,data):
        self.data =data 
        self.next = None
class Linkedliststack :

    def __init__(self):
        self.top =None
        self._size = 0

    def push(self,item):
        new_node= Node(item)
        new_node.next = self.top
        self.top = new_node
        self._size += 1

    def pop(self):
        if self.is_empty():
            print("stack is empty")
            return None
        poppend_item = self.top.data
        self.top = self.top.next
        self._size -=1
        return None
    
    def peek(self):
        if self.is_empty():
            print("stack is empty")
            return None
        return self.top is None
    def is_empty(self):
        return self.top is None
    def size(self):
        return self._size
    
ll_stack = Linkedliststack()
ll_stack.push(1)
ll_stack.push(2)
ll_stack.push(3)

print("stack size:",ll_stack.size())
print("top item:",ll_stack.peek())
print("popped item:",ll_stack.pop())
print("stack size after pop:",ll_stack.size())

    