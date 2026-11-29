class LRUCache:
    class Node:
        def __init__(self, k = -1, v = -1, n = None, p = None):
            self.key = k
            self.val = v
            self.next = n
            self.prev = p

    def __init__(self, capacity: int):
        self.cache = {}
        self.head = None
        self.tail = None
        self.size = capacity

    def moveFront(self, node):
        if not self.head:
            self.head = self.tail = node
            return
        
        if node == self.head:
            return

        if node.prev:
            node.prev.next = node.next

        if node.next:
            node.next.prev = node.prev

        if node == self.tail:
            self.tail = node.prev

        node.next = self.head
        node.prev = None
        self.head.prev = node
        self.head = node

    def get(self, key: int) -> int:
        if key in self.cache:
            self.moveFront(self.cache[key])
            return self.cache[key].val
        return -1
        
    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache[key].val = value
            self.moveFront(self.cache[key])
            return
        
        node = self.Node(key, value)
        self.cache[key] = node
        if not self.head:
            self.head = self.tail = node
            return
        else:
            self.tail.next = node
            node.prev = self.tail
            self.tail = node
            self.moveFront(node)

        while len(self.cache) > self.size:
            temp = self.tail
            del self.cache[temp.key]
            self.tail = self.tail.prev
            if self.tail:
                self.tail.next = None
            else:
                self.head = None
            
# Your LRUCache object will be instantiated and called as such:
# obj = LRUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)