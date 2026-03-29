#!/usr/bin/env python3
"""Hash map that preserves insertion order."""
import sys

class Node:
    def __init__(self, key, val):
        self.key, self.val = key, val
        self.prev = self.next = None; self.bucket_next = None

class LinkedHashMap:
    def __init__(self, cap=16):
        self.cap = cap; self.buckets = [None]*cap; self.size = 0
        self.head = self.tail = None; self.index = {}
    def _hash(self, key): return hash(key) % self.cap
    def put(self, key, val):
        if key in self.index:
            self.index[key].val = val; return
        n = Node(key, val); self.index[key] = n; h = self._hash(key)
        n.bucket_next = self.buckets[h]; self.buckets[h] = n
        if self.tail: self.tail.next = n; n.prev = self.tail
        else: self.head = n
        self.tail = n; self.size += 1
    def get(self, key):
        return self.index[key].val if key in self.index else None
    def delete(self, key):
        if key not in self.index: return False
        n = self.index.pop(key)
        if n.prev: n.prev.next = n.next
        else: self.head = n.next
        if n.next: n.next.prev = n.prev
        else: self.tail = n.prev
        self.size -= 1; return True
    def items(self):
        n = self.head
        while n: yield n.key, n.val; n = n.next

def main():
    m = LinkedHashMap()
    for k in ["banana","apple","cherry","date"]: m.put(k, len(k))
    print("Insertion order:", list(m.items()))
    m.delete("apple"); print("After delete apple:", list(m.items()))

if __name__ == "__main__": main()
