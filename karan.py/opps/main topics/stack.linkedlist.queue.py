# queue_linkedlist.py

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedListQueue:
    def __init__(self):
        self.front = None
        self.rear = None
        self._size = 0

    # Enqueue
    def enqueue(self, item):
        new_node = Node(item)

        if self.is_empty():
            self.front = new_node
            self.rear = new_node
        else:
            self.rear.next = new_node
            self.rear = new_node

        self._size += 1

    # Dequeue
    def dequeue(self):
        if self.is_empty():
            print("Queue is empty")
            return None

        dequeued_item = self.front.data
        self.front = self.front.next
        self._size -= 1

        if self.front is None:
            self.rear = None

        return dequeued_item

    # Peek
    def peek(self):
        if self.is_empty():
            print("Queue is empty")
            return None

        return self.front.data

    # Check if queue is empty
    def is_empty(self):
        return self._size == 0

    # Size of queue
    def size(self):
        return self._size

    # Display queue
    def display(self):
        temp = self.front

        if temp is None:
            print("Queue is empty")
            return

        while temp:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")


# ---------------- Driver Code ----------------

ll_queue = LinkedListQueue()

ll_queue.enqueue(10)
ll_queue.enqueue(20)
ll_queue.enqueue(30)
ll_queue.enqueue(40)

print("Queue:")
ll_queue.display()

print("Front:", ll_queue.peek())

print("Dequeued:", ll_queue.dequeue())

print("Queue after dequeue:")
ll_queue.display()

print("Size:", ll_queue.size())