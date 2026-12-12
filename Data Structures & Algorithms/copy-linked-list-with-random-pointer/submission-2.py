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
        #create map of all new nodes

        nodeMap = {None:None}

        #go through old list and create refs to them
        cur = head
        while cur:
            newNode = Node(cur.val)
            nodeMap[cur] = newNode
            cur= cur.next
        
        cur = head
        while cur:
            copy = nodeMap[cur]
            copy.next = nodeMap[cur.next]
            copy.random = nodeMap[cur.random]
            cur = cur.next

        return nodeMap[head]
        
