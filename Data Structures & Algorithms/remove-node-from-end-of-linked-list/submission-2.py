# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(0,head)
        count = 0
        def dfs(node):
            nonlocal count
            if not node:
                return None
            dfs(node.next)
            count += 1
            if count == n + 1:
                node.next = node.next.next
            
        dfs(dummy)
        return dummy.next
            

        
