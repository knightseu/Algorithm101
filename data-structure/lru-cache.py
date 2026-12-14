class Node:
    def __init__(self, value:int, key:int=None):
        self.value = value
        self.key = key
        self.prev = None
        self.next = None

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.data = {}
        self.head = Node(0)
        self.tail = Node(0)
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def _remove_from_list(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
        node.prev = None
        node.next = None
    
    def _add_to_front(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node

    def _move_to_front(self, node):
        if self.head.next == node: #already front
            return

        # take node from list
        self._remove_from_list(node)

        # add to front
        self._add_to_front(node)
    
    def _remove_last(self):
        if self.tail.prev == self.head:
            return
        
        prevnode = self.tail.prev
        self._remove_from_list(prevnode)
        return prevnode

    def get(self, key: int) -> int:
        if key not in self.data:
            return None
        
        node = self.data[key]
        # move node to front
        self._move_to_front(node)

        return node.value

        

    def put(self, key: int, value: int) -> None:
        if key in self.data:
            node = self.data[key]
            node.value = value
            self._move_to_front(node)
            return
        
        # new key now
        node = Node(value, key)
        self.data[key] = node
        self._add_to_front(node)

        if len(self.data) > self.capacity:
            lnode = self._remove_last()
            del self.data[lnode.key]

    def print(self):
        head = self.head
        while head != self.tail:
            head = head.next
            print(head.value)
        
        


# TC1
obj = LRUCache(2)
obj.put(1, 1)
obj.put(2, 2)
a = obj.get(1)

obj.put(3, 3)
a = obj.get(2)
print(a)
obj.put(4, 4)
obj.get(1)
obj.get(3)
obj.get(4)
obj.print()

# TC2