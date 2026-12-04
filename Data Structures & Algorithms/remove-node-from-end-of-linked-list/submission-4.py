# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0, head)
        curr1, curr2 = dummy, dummy

        while n > 0:
            curr1 = curr1.next 
            n -= 1
        
        while curr1.next:
            curr1 = curr1.next
            curr2 = curr2.next
        
        curr2.next = curr2.next.next

        return dummy.next

        