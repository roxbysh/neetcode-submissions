# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        newhead = head
        fast = head.next
        while fast and fast.next:
            newhead = newhead.next
            fast = fast.next.next
        secondHalf = newhead.next
        newhead.next = None
        rev = self.reverseList(secondHalf)
        newhead = head
        res = head

        first, second = head, rev
        while second:
            temp1, temp2 = first.next, second.next
            first.next = second
            second.next = temp1
            first, second = temp1, temp2
        

    def get_length(self, head: Optional[ListNode]) -> int:
        """Calculates and returns the length of the linked list."""
        count = 0
        current_node = head
        while current_node:
            count += 1
            current_node = current_node.next
        return count
    
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        
        newHead = head
        if head.next:
            newHead = self.reverseList(head.next)
            head.next.next = head
        head.next = None
        return newHead
        