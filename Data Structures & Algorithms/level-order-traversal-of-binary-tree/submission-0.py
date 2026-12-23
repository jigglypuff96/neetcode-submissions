# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        prevLayer = [root]
        res = []
        while True:
            currLayer = []
            prevLayerVal = []
            while prevLayer:
                
                parentNode = prevLayer.pop(0)
                prevLayerVal.append(parentNode.val)
                if parentNode.left:
                    currLayer.append(parentNode.left)
                if parentNode.right:
                    currLayer.append(parentNode.right)
            res.append(prevLayerVal)
            prevLayer = currLayer
            if not prevLayer:
                break
        return res
            
 