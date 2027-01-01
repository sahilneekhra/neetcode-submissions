# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


# 2 -> 4 -> 6 -> 8 -> None
# 2 -> 8 -> 4 -> 6 -> None
# first = 2 -> 4 -> 6
# second =  8 -> None
# SIZE OF LIST = 0-3 = 4
# curr = 2 -> None
# curr = 2 -> 8 -> None



class Solution:

    def reorderList(self, head: Optional[ListNode]) -> None:

        slow, fast = head, head.next

        # getting first half
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        second = slow.next
        slow.next = None

        # reversing second list
        prev = None
        while second :
            nxt = second.next
            second.next = prev
            prev = second
            second = nxt

        first,second = head,prev
        
        while second:
            nxt1 = first.next
            nxt2 = second.next
            first.next = second
            second.next = nxt1
            first = nxt1
            second = nxt2




