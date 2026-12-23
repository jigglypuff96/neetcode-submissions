class ListNode:
    def __init__(self, val=0, prev=None, nxt=None):
        self.val = val
        self.prev = prev
        self.next = nxt
    
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        prevLayer = [root]
        smallest = ListNode(-1)
        largest = ListNode(1001)
        cache = {}

        cache[root.val] = ListNode(root.val)
        smallest.next = cache[root.val]
        largest.prev = cache[root.val]
        cache[root.val].next = largest
        cache[root.val].prev = smallest

        while prevLayer:
            currLayer = []
            while prevLayer:
                parentNode = prevLayer.pop(0)

                if parentNode.left:
                    currLayer.append(parentNode.left)
                    cache[parentNode.left.val] = ListNode(parentNode.left.val)
                    leftListNode = cache[parentNode.left.val]
                    parentPrev = cache[parentNode.val].prev

                    parentPrev.next = leftListNode
                    leftListNode.next = cache[parentNode.val]
                    leftListNode.prev = parentPrev
                    cache[parentNode.val].prev = leftListNode

                if parentNode.right:
                    currLayer.append(parentNode.right)   # 改这里
                    cache[parentNode.right.val] = ListNode(parentNode.right.val)
                    rightListNode = cache[parentNode.right.val]
                    parentAfter = cache[parentNode.val].next

                    parentAfter.prev = rightListNode
                    rightListNode.next = parentAfter
                    cache[parentNode.val].next = rightListNode
                    rightListNode.prev = cache[parentNode.val]

            prevLayer = currLayer

        i = 0
        cur = smallest
        while i < k:
            cur = cur.next
            i += 1

        return cur.val