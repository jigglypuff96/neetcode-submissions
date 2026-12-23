# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        slow,fast = head, head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        #slow now is at the middle, if [2,4,6,8,10], then slow is 6, if [2,4,6,8] then slow is 4
        # 可以开始从slow的next来整理整个 右边的half了 
        # 右边的half想要变成 10->8 (例子1)， 或者8->6 (例子2)
        prev, curr = None, slow.next # 注意右边half的最后一个其实是 slow.next （当然真正的最后一个是 none，但是有数值的最后一个是 slow.next）

        # slow的使命完成了， 清理一下左边的half， slow的next 现在就应该是none了，这样左边的half就结束了
        slow.next = None

        # 现在彻底来 reverse整个右边
        while curr: # ！！！ 注意 在reverse的时候 这里应该是curr 而不是 curr.next 不然会漏掉最后一个curr，因为每一个curr都是待处理的，就是还没有处理
            nxt = curr.next
            curr.next = prev
            prev = curr
            curr = nxt
        # 好了右边reverse完的head 就是curr - 错❌ ！！！ 右边那条的head应该是prev，因为curr现在ideally就变成none了才能退出上面的while loop
        right = prev
        
        #现在来merge 左右
        left = head
        '''
        2->4->6->None
        10->8->None

        2->10->4, left = 4, right = 8,
        2->10->4->8->6(->None), left =6, right = None
        '''
        while right:
            temp1 = left.next
            temp2 = right.next

            left.next = right
            right.next = temp1
            

            left = temp1
            right = temp2
        

        
        
        
        
        
        