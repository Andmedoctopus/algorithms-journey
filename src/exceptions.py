class TableOverflowError(Exception):
    def __init__(self):
        super().__init__("Table overflowed. Can't insert more value")


class CollisionError(Exception):
    def __init__(self, key):
        super().__init__(f"Faced collision with key {key}")
