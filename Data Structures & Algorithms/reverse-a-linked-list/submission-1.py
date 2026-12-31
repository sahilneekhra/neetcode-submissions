# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        curr = head
        prev = None
        while curr:  # 1 -> 2 -> 3
            nxt = curr.next  # 2
            curr.next = prev # None
            prev = curr      # 1 -> None
            curr = nxt       # 2 -> 3
        return prev