# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:

        new_list = ListNode()
        dummy = new_list
        rem = 0

        while l1 and l2:
            s = l1.val + l2.val + rem
            dummy.next = l1
            dummy.next.val = s%10
            rem = s // 10
            l1 = l1.next
            l2 = l2.next
            dummy = dummy.next

        rem_list = l1 if l1 else l2
        dummy.next = rem_list
        
        while dummy.next:
            s = rem + dummy.next.val
            if rem == 0:
                return new_list.next
            else:
                dummy.next.val = s%10
                rem = s // 10
            dummy = dummy.next
        if rem != 0:
            dummy.next = ListNode(rem)
        return new_list.next