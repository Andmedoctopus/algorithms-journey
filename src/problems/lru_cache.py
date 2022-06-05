"""
LRU Cache
https://leetcode.com/problems/lru-cache/
"""


class LRUCache:
    def __init__(self, capacity: int):
        self.capacity = capacity
        self.last_used_keys = []
        self.cache = {}

    def get(self, key: int) -> int:
        try:
            self.last_used_keys.remove(key)
            self.last_used_keys.insert(0, key)
        except:
            pass
        return self.cache.get(key, -1)

    def put(self, key: int, value: int) -> None:
        self.cache[key] = value
        self.last_used_keys.insert(0, key)
        if len(self.last_used_keys) > self.capacity:
            to_delete = self.last_used_keys.pop()
            try:
                self.cache.pop(to_deletee)
