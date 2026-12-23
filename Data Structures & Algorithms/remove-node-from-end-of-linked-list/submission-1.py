# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        slow, fast = head, head
        if not head:
            return head
        
        count = 0
        while slow and fast and fast.next and slow.next and fast.next.next:
            slow = slow.next
            fast = fast.next.next
            count = count + 1
        if fast and fast.next:
            totalCount = count *2 + 1 +1
        elif fast:
            totalCount = count *2 + 1
        else:
            totalCount = count*2
        indexToRemove = totalCount - n
        if indexToRemove > count:
            while count < indexToRemove -1:
                slow = slow.next
                count += 1
        else:
            count = 0
            slow = head
            if count >= indexToRemove:
                head = head.next
                return head
            while count < indexToRemove - 1:
                slow = slow.next
                count += 1
        # print (slow.val)
        if not slow:
            return head
        if slow.next and slow.next.next:
            slow.next = slow.next.next
        else:
            slow.next= None
        return head
            

        
