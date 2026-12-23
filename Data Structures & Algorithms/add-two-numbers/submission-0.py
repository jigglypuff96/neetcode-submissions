# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        def dfs (node1, node2, carry):
            if not node1 and not node2 and carry == 0:
                return None

            currSum = 0
            if node1:
                currSum += node1.val
            if node2:
                currSum += node2.val
            currSum += carry
            carry = currSum // 10
            if not node1:
                node1 = None
            else:
                node1 = node1.next
            if not node2:
                node2 = None
            else: 
                node2 = node2.next
            head = ListNode(currSum%10, dfs(node1, node2, carry))
            return head
        return dfs(l1, l2, 0)
                 