# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        values = dict()
        index = 0
        while head:
            if values.get(head.val):
                return True
            values[head.val] = index
            index += 1
            head = head.next
        return False
