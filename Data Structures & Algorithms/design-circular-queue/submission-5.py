class Node:
    def __init__(self, val = None, next = None):
        self.val = val
        self.next = next

class MyCircularQueue:

    def __init__(self, k: int):
        self.head = self.tail = None
        self.capacity = k
        self.size = 0

    def enQueue(self, value: int) -> bool:
        if self.size == self.capacity:
            return False
        new = Node(value)
        if self.size == 0:
            self.head = self.tail = new
        else:
            self.head.next = new
            self.head = new
        self.size += 1
        return True
        

    def deQueue(self) -> bool:
        if self.size == 0:
            return False
        self.size -= 1
        prev_tail = self.tail
        self.tail = self.tail.next
        del prev_tail
        return True
        

    def Front(self) -> int:
        if self.size == 0:
            return -1
        return self.tail.val
        

    def Rear(self) -> int:
        if self.size == 0:
            return -1
        return self.head.val
        

    def isEmpty(self) -> bool:
        return self.size == 0
        

    def isFull(self) -> bool:
        return self.size == self.capacity
       


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()