# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:

        if not head:
            return head
        res = ListNode(head.val)
        while head.next:
            res = ListNode(head.next.val, res)
            head = head.next
        return res

            
        