class FreqStack:

    def __init__(self):
        self.stacks = []
        self.freqs = {}

    def push(self, val: int) -> None:
        self.freqs[val] = 1 + self.freqs.get(val, 0)
        freq = self.freqs[val]
        if len(self.stacks) < freq:
            self.stacks.append([])
        self.stacks[freq - 1].append(val)
        
        
    def pop(self) -> int:
        res = self.stacks[-1].pop()
        if len(self.stacks[-1]) == 0:
            self.stacks.pop()
        self.freqs[res] -= 1
        return res

        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()