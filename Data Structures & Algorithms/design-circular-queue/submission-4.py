class MyCircularQueue:

    def __init__(self, k: int):
        self.q = [0] * k
        self.front = 0
        self.back = 0
        self.capacity = k
        
    def enQueue(self, value: int) -> bool:
        if self._Size() == self.capacity:
            return False
        self.q[self.back % self.capacity] = value
        self.back += 1
        return True

    def deQueue(self) -> bool:
        if self._Size() == 0:
            return False
        self.front += 1
        return True
        
    def Front(self) -> int:
        if self._Size() == 0:
            return -1
        return self.q[self.front % self.capacity]

    def Rear(self) -> int:
        if self._Size() == 0:
            return -1
        return self.q[(self.back - 1) % self.capacity]
        
    def _Size(self) -> int:
        return self.back - self.front

    def isEmpty(self) -> bool:
        return self._Size() == 0

    def isFull(self) -> bool:
        return self._Size() == self.capacity
        


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()