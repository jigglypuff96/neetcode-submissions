# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if not subRoot:
            return True
        if not root:
            return False

        if self.compareWithSubtree(subRoot, root):
            return True
        return (self.isSubtree(root.left,subRoot) or
            self.isSubtree(root.right,subRoot))


    def compareWithSubtree(self, subRoot, mainRoot):
        if not subRoot and not mainRoot:
            return True
        if not subRoot:
            return False
        if not mainRoot:
            return False
        if subRoot.val != mainRoot.val:
            return False
        return True and self.compareWithSubtree(subRoot.left, mainRoot.left) and self.compareWithSubtree(subRoot.right, mainRoot.right)
    