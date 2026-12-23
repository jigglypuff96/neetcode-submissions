


class Node:
    def __init__(self, key=0, val=0):
        #双向链表 每个之间的连接都是双向的
        self.key = key
        self.val = val
        self.prev = None
        self.next = None


class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {}  # key -> node

        # dummy nodes
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head


    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        
        node = self.cache[key]

        # 🔥 remove node
        node.prev.next = node.next
        node.next.prev = node.prev

        # 🔥 insert to front
        node.next = self.head.next
        node.prev = self.head
        self.head.next.prev = node
        self.head.next = node

        return node.val


    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            node = self.cache[key]
            node.val = value

            # 🔥 remove node
            node.prev.next = node.next
            node.next.prev = node.prev

            # 🔥 insert to front
            node.next = self.head.next
            node.prev = self.head
            self.head.next.prev = node
            self.head.next = node

        else:
            node = Node(key, value)
            self.cache[key] = node

            # 🔥 insert to front
            node.next = self.head.next
            node.prev = self.head
            self.head.next.prev = node
            self.head.next = node

            # ❗ check capacity
            if len(self.cache) > self.capacity:
                # 最久没用的节点（tail 前一个）
                lru = self.tail.prev

                # 🔥 remove lru
                lru.prev.next = self.tail
                self.tail.prev = lru.prev

                # 🔥 delete from dict
                del self.cache[lru.key]