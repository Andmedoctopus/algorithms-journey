from typing import Any
from abc import ABC, abstractmethod


from tasks.src.entities import HashTableNode
from tasks.src.exceptions import CollisionError


class AbstractHashTable(ABC):
    @abstractmethod
    def insert(self, key: Any, value: Any) -> None:
        pass

    @abstractmethod
    def get(self, key: Any) -> Any:
        pass

    @abstractmethod
    def delete(self, key) -> None:
        pass

    @abstractmethod
    def calculate_hash(self, key: Any) -> int:
        pass


class SimpleHashTable(AbstractHashTable):
    def __init__(self, table_size=None):
        self.table_size = 701
        self.empty_value_marker = (object(),)
        self.empty_node = HashTableNode(key=self.empty_value_marker, value=None)

        if table_size is not None:
            self.table_size = table_size

        self.init_table()

    def init_table(self):
        self.table = [self.empty_node for i in range(self.table_size)]

    def calculate_hash(self, key: int) -> int:
        if not isinstance(key, int):
            raise NotImplementedError()

        return key % self.table_size

    def have_collison(self, key) -> bool:
        try:
            node = self.get_node(key)
        except KeyError:
            return False

        return node.key != key

    def insert(self, key: Any, value: Any) -> None:
        if self.have_collison(key):
            raise CollisionError(key)

        index = self.calculate_hash(key)
        self.table[index] = HashTableNode(key=key, value=value)

    def get(self, key: Any) -> Any:
        return self.get_node(key).value

    def delete(self, key) -> None:
        self.get(key)
        index = self.calculate_hash(key)
        self.table[index] = self.empty_node

    def get_node(self, key) -> HashTableNode:
        index = self.calculate_hash(key)

        if self.table[index] is self.empty_node:
            raise KeyError

        return self.table[index]


class NoCollisionSimpleHashTable(SimpleHashTable):
    def init_table(self):
        self.table = [[] for i in range(self.table_size)]

    def get_node(self, key) -> HashTableNode:
        index = self.calculate_hash(key)

        for node in self.table[index]:
            if node.key == key:
                return node

        raise KeyError

    def insert(self, key: Any, value: Any) -> None:
        index = self.calculate_hash(key)

        for node in self.table[index]:
            if node.key == key:
                node.value = value
                return

        self.table[index].append(HashTableNode(key=key, value=value))

    def delete(self, key) -> None:
        self.get(key)
        index = self.calculate_hash(key)

        for index, node in enumerate(self.table[index]):
            if node.key == key:
                self.table.pop(index)
                return
