"""
Find Median from Data Stream
https://leetcode.com/problems/find-median-from-data-stream/
"""

import heapq


class MedianFinder:
    def __init__(self):
        self.left_heap = []
        self.right_heap = []

    def add_value(self, num: int):
        left_len = len(self.left_heap)
        right_len = len(self.right_heap)

        if left_len == right_len == 0:
            heapq.heappush(self.left_heap, -num)
            return

        if -self.left_heap[0] > num:
            heapq.heappush(self.left_heap, -num)
            left_len += 1
        else:
            heapq.heappush(self.right_heap, num)
            right_len += 1

        if abs(left_len - right_len) > 1:
            self.rebalance()

    def rebalance(self):
        left_len = len(self.left_heap)
        right_len = len(self.right_heap)

        if left_len > right_len:
            heapq.heappush(self.right_heap, -heapq.heappop(self.left_heap))
        else:
            heapq.heappush(self.left_heap, -heapq.heappop(self.right_heap))

    def find_median(self) -> float:
        left_len = len(self.left_heap)
        right_len = len(self.right_heap)

        if left_len == right_len:
            return (-self.left_heap[0] + self.right_heap[0]) / 2
        if left_len > right_len:
            return -self.left_heap[0]
        return self.right_heap[0]

    def addNum(self, num: int) -> None:
        return self.add_value(num)

    def findMedian(self) -> float:
        return self.find_median()
