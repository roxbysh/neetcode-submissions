# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        head = temp = None
        carry = 0
        while l1 and l2:
            cur = (l1.val + l2.val + carry) % 10
            carry = 1 if (l1.val + l2.val + carry) >= 10 else 0
            if not head:
                head = ListNode(cur)
                temp = head
            else:
                temp.next = ListNode(cur)
                temp = temp.next
            l1 = l1.next
            l2 = l2.next
        while l1:
            cur = (l1.val + carry) % 10
            carry = 1 if (l1.val + carry) >= 10 else 0
            temp.next = ListNode(cur)
            temp = temp.next
            l1 = l1.next
        while l2:
            cur = (l2.val + carry) % 10
            carry = 1 if (l2.val + carry) >= 10 else 0
            temp.next = ListNode(cur)
            temp = temp.next
            l2 = l2.next
        if carry > 0:
            temp.next = ListNode(carry)
        return head
            
        
