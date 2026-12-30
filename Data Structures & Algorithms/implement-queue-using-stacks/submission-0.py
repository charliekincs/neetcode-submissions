class MyQueue:

    def __init__(self):
        self.stack = []
        self.outgoing = []
        

    def push(self, x: int) -> None:
        self.stack.append(x)        
        

    def pop(self) -> int:
        if self.outgoing:
            return self.outgoing.pop()
        
        for _ in range(len(self.stack)):
            self.outgoing.append(self.stack.pop())
        return self.outgoing.pop()
        


    def peek(self) -> int:
        return self.outgoing[-1] if self.outgoing else self.stack[0]
        

    def empty(self) -> bool:
        return not self.outgoing and not self.stack
        


# Your MyQueue object will be instantiated and called as such:
# obj = MyQueue()
# obj.push(x)
# param_2 = obj.pop()
# param_3 = obj.peek()
# param_4 = obj.empty()