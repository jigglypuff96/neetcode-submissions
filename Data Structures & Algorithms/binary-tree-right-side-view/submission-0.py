# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        prevLayer = [root]
        res = []
        while True:
            currLayer = []
            while prevLayer:
                parentNode = prevLayer.pop(0)
                if parentNode.left:
                    currLayer.append(parentNode.left)
                if parentNode.right:
                    currLayer.append(parentNode.right)
            res.append(parentNode.val)
            prevLayer = currLayer
            if not prevLayer:
                break
        return res