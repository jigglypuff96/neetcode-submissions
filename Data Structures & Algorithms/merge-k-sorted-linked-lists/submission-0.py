# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        result = ListNode(0)
        cur = result
        while True:
            mini = 1001
            for i in range(len(lists)):
                if not lists[i]:
                    continue
                if lists[i].val < mini:
                    mini_index = i
                    mini = lists[i].val
            if mini == 1001:
                break
            cur.next = lists[mini_index]
            lists[mini_index] = lists[mini_index].next
            cur = cur.next
        return result.next
            
            