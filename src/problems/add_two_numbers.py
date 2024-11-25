# https://leetcode.com/problems/add-two-numbers/


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode(val={self.val}, next={self.next})"


def add_two_numbers(l1: ListNode | None, l2: ListNode | None) -> ListNode:
    carry = 0
    prev_result = root = None
    while l1 or l2 or carry:
        total = carry
        if l1:
            total += l1.val
            l1 = l1.next

        if l2:
            total += l2.val
            l2 = l2.next

        digit = total % 10
        carry = total // 10
        result = ListNode(digit)

        if prev_result is None:
            root = prev_result = result
        else:
            prev_result.next = result
            prev_result = result

    if root is None:
        raise ValueError
    return root
