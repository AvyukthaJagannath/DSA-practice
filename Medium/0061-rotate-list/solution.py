# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def rotateRight(self, head: ListNode | None, k: int) -> ListNode | None:
        if not head or not head.next or k == 0:
            return head

        # 1. Compute length n and find the current tail
        n = 1
        tail = head
        while tail.next:
            tail = tail.next
            n += 1

        # 2. Effective rotations needed
        steps = k % n
        if steps == 0:
            return head

        # 3. Connect tail to head to make it circular
        tail.next = head

        # 4. Find new tail at index (n - steps - 1) from head
        new_tail = head
        for _ in range(n - steps - 1):
            new_tail = new_tail.next

        new_head = new_tail.next
        new_tail.next = None
        return new_head
