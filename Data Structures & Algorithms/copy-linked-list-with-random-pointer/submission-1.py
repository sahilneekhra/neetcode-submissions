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
        dummy = Node(0,None,None)
        oldToCopy = {}
        curr = head

        while curr:
            new_node = Node(curr.val,None,None)
            oldToCopy[curr] = new_node
            curr = curr.next

        curr = head
        while curr:
            node = oldToCopy[curr]
            node.next = oldToCopy[curr.next]  if curr.next else None
            node.random = oldToCopy[curr.random] if curr.random else None
            curr = curr.next
        
        return oldToCopy[head]