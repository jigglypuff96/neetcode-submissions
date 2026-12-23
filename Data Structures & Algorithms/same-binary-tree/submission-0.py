# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, one: Optional[TreeNode], two: Optional[TreeNode]) -> bool:
        if not one and not two:
            return True
        if one and not two:
            return False
        if two and not one:
            return False
        if one.val != two.val:
            return False
        return self.isSameTree(one.left, two.left) and self.isSameTree(one.right, two.right)