class ListNode:
    def __init__(self, key = None, val = None, freq = 0, prev = None, next = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next
        self.freq = freq

class LinkedList:
    def __init__(self):
        self.head = ListNode()
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head
        self.size = 0
    
    def append_right(self, node):
        cur_prev = self.tail.prev
        self.tail.prev = node
        cur_prev.next = node
        node.prev = cur_prev
        node.next = self.tail
        self.size += 1
    
    def remove(self, node):
        cur_prev = node.prev
        cur_next = node.next
        cur_prev.next = cur_next
        cur_next.prev = cur_prev
        self.size -= 1
    
    def pop_left(self):
        node_to_rm = self.head.next
        if node_to_rm is self.tail:
            return None
        self.remove(node_to_rm)
        return node_to_rm


class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}
        self.buckets = []
        self.min_freq = 0
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        node = self.cache[key]
        self.buckets[node.freq - 1].remove(node)
        node.freq += 1
        if len(self.buckets) < node.freq:
            self.buckets.append(LinkedList())
        self.buckets[node.freq - 1].append_right(node)
        if self.buckets[self.min_freq - 1].size == 0:
            self.min_freq += 1
        return node.val


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            self.buckets[node.freq - 1].remove(node)
            node.freq += 1
            node.val = value
            if len(self.buckets) < node.freq:
                self.buckets.append(LinkedList())
            self.buckets[node.freq - 1].append_right(node)
            if self.buckets[self.min_freq - 1].size == 0:
                self.min_freq += 1
            return
        if len(self.cache) == self.capacity:
            node = self.buckets[self.min_freq - 1].pop_left()
            del self.cache[node.key]

        node = ListNode(key, value, freq=1)
        if len(self.buckets) < node.freq:
            self.buckets.append(LinkedList())
        self.buckets[node.freq - 1].append_right(node)
        self.cache[key] = node
        self.min_freq = 1



# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)