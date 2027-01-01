"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        if not head:
            return None
        new_list = Node(0,None,None)
        oldToCopy = {}
        curr = head
        dummy = new_list

        while curr:
            dummy.next = Node(curr.val,None,None)
            oldToCopy[curr] = dummy.next
            curr = curr.next
            dummy = dummy.next

        curr = head
        while curr:
            node = oldToCopy[curr]
            node.random = oldToCopy[curr.random]  if curr.random else None
            curr = curr.next
        
        return new_list.next