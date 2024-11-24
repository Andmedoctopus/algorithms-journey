# https://leetcode.com/problems/add-two-numbers/


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

    def __repr__(self):
        return f"ListNode(val={self.val}, next={self.next})"


def add_two_numbers(l1: ListNode, l2: ListNode) -> ListNode:
    carry = 0
    prev_result = root = None
    while True:
        value1 = l1.val
        value2 = l2.val
        sum = value1 + value2 + carry
        carry = sum // 10
        result = ListNode(sum - 10 * carry)

        if prev_result is None:
            root = prev_result = result
        else:
            prev_result.next = result
            prev_result = result

        if l1.next is None and l2.next is None and carry == 0:
            break

        if l1.next is None:
            l1 = ListNode(0)
        else:
            l1 = l1.next

        if l2.next is None:
            l2 = ListNode(0)
        else:
            l2 = l2.next



    if root is None:
        raise ValueError
    return root
