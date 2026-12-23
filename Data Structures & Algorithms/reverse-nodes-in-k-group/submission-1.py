# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        cur = head
        #cur指针负责一直移动

        for _ in range(k):
            if not cur:
                return head
            cur = cur.next
        prev = None
        #reset cur to head
        cur = head
        for _ in range(k):
            nxt = cur.next
            cur.next = prev
            prev = cur
            cur = nxt
        # 此时的head 已经变成尾巴
        head.next = self.reverseKGroup(cur,k)
        return prev

        