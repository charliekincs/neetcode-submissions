class FreqStack:

    def __init__(self):
        self.buckets = defaultdict(list)
        self.freqs = defaultdict(int)
        self.max_freq = 0
        

    def push(self, val: int) -> None:
        self.freqs[val] += 1
        freq = self.freqs[val]
        self.buckets[freq].append(val)
        self.max_freq = max(self.max_freq, freq)
        

    def pop(self) -> int:
        res = self.buckets[self.max_freq].pop()
        if len(self.buckets[self.max_freq]) == 0:
            self.max_freq -= 1
        self.freqs[res] -= 1
        return res
        


# Your FreqStack object will be instantiated and called as such:
# obj = FreqStack()
# obj.push(val)
# param_2 = obj.pop()