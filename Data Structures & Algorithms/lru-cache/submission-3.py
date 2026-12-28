class ListNode:
    def __init__(self, key = None, val = None, prev = None, next = None):
        self.key = key
        self.val = val
        self.prev = prev
        self.next = next

class LinkedList:
    def __init__(self):
        self.head = ListNode() # sentinel nodes
        self.tail = ListNode()
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def remove(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        return node
    
    def append_right(self, node):
        prev_prev = self.tail.prev
        self.tail.prev = node
        node.next = self.tail
        node.prev = prev_prev
        prev_prev.next = node
    
    def pop_left(self):
        return self.remove(self.head.next)


class LRUCache:

    def __init__(self, capacity: int):
        self.cache = {}
        self.capacity = capacity
        self.recency_list = LinkedList()
        

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        res = self.cache[key]
        self.recency_list.remove(res)
        self.recency_list.append_right(res)
        return res.val
        

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value
            self.recency_list.remove(node)
            self.recency_list.append_right(node)
        else:
            node = ListNode(key, value)
            self.recency_list.append_right(node)
            self.cache[key] = node
            if len(self.cache) > self.capacity:
                removed = self.recency_list.pop_left()
                del self.cache[removed.key]
            
        
