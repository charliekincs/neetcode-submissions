class ListNode:
    def __init__(self, key = None, val = None, prev = None, next = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next


class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.head = self.tail = None
        self.capacity = capacity

    def _move_to_front(self, key):
        node = self.cache[key]

        prev_head = self.head
        self.head = node
        self.head.prev = prev_head
        self.head.next = None
        if prev_head:
            prev_head.next = self.head
        else:
            self.tail = self.head
        
    def _remove(self, key):
        node = self.cache[key]
        if node == self.tail:
            self.tail = self.tail.next
            self.tail.prev = None
        else:
            node.prev.next = node.next
            node.next.prev = node.prev

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        if len(self.cache) == 1 or self.cache[key] == self.head:
            return self.cache[key].val
        self._remove(key)
        self._move_to_front(key)
        return self.cache[key].val
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            if len(self.cache) == 1 or self.cache[key] == self.head:
                return
            self._remove(key)
            self._move_to_front(key)
            return
        if len(self.cache) == self.capacity:
            if len(self.cache) == 1:
                del self.cache[self.tail.key]
                self.tail = None
                self.head = None
            else:
                tail_key = self.tail.key
                self.tail.next.prev = None
                self.tail = self.tail.next
                del self.cache[tail_key]

        node = ListNode(key, value)
        self.cache[key] = node
        self._move_to_front(key)
