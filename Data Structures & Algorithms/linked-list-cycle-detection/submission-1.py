# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        if not head:
            return False
        rabbit = head.next
        while head.next:
            if rabbit == head:
                return True
            if rabbit.next and rabbit.next.next:
                rabbit = rabbit.next.next
            else:
                return False
            head = head.next
            
        
        return False