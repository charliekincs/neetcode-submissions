class LFUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.buckets = defaultdict(OrderedDict)
        self.min_freq = 0
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        val, freq = self.cache[key]
        del self.buckets[freq][key]
        if len(self.buckets[self.min_freq]) == 0:
            self.min_freq += 1
        freq += 1
        self.cache[key] = (val, freq)
        self.buckets[freq][key] = val
        return val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            val, freq = self.cache[key]
            if key in self.buckets[freq]:
                del self.buckets[freq][key]
            freq += 1
            self.buckets[freq][key] = value
            self.cache[key] = (value, freq)
            if len(self.buckets[self.min_freq]) == 0:
                self.min_freq += 1
        else:
            if len(self.cache) == self.capacity:
                k, v = self.buckets[self.min_freq].popitem(last=False)
                del self.cache[k]
            self.cache[key] = (value, 1)
            self.buckets[1][key] = value
            self.min_freq = 1
        


        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)