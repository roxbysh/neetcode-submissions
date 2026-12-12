class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        length = self.get_length(head)
        
        # Create a dummy node to handle edge cases (like removing the head)
        dummy = ListNode(0, head)
        current = dummy
        
        # We want to reach the node BEFORE the one we want to delete.
        # That node is at position (length - n) from the dummy.
        steps_to_node_before = length - n
        
        for _ in range(steps_to_node_before):
            current = current.next
            
        # Skip the target node
        current.next = current.next.next
        
        return dummy.next

    def get_length(self, head: Optional[ListNode]) -> int:
        count = 0 
        while head:
            count += 1
            head = head.next
        return count