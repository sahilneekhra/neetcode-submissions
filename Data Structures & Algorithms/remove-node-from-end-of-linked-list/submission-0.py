# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

# total size
# 

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        
        # size 
        curr = head
        tmp = head
        size = 0
        while curr:
           curr = curr.next
           size +=1
        print(size)
        print(size - n)

        # Step 2: Handle removal of head
        if size == n:
            return head.next

        iter = 0
        while iter < size - n - 1:
            tmp = tmp.next
            iter+=1
        
        skip = tmp.next
        nxt = tmp.next.next
        tmp.next = nxt
        return head
