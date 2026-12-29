class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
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
            del self.buckets[freq][key]
            if len(self.buckets[self.min_freq]) == 0:
                self.min_freq += 1
            freq += 1
            self.cache[key] = (value, freq)
            self.buckets[freq][key] = value
        else:
            new = (value, 1)
            self.cache[key] = new
            self.buckets[1][key] = value
            if len(self.cache) > self.capacity:
                k, v = self.buckets[self.min_freq].popitem(last=False)
                del self.cache[k]
            self.min_freq = 1
        


# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)