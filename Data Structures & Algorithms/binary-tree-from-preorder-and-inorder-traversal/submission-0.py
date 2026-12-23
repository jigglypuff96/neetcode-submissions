# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder or not inorder:
            return None
        #要记得把root变成treenode!!!
        root = TreeNode(preorder[0])
        rootIndexInInorderToKnowLeftAndRightTreeSize = inorder.index(preorder[0])

        root.left = self.buildTree(preorder[1:rootIndexInInorderToKnowLeftAndRightTreeSize + 1], inorder[:rootIndexInInorderToKnowLeftAndRightTreeSize])
        root.right = self.buildTree(preorder[rootIndexInInorderToKnowLeftAndRightTreeSize+1:], inorder[rootIndexInInorderToKnowLeftAndRightTreeSize+1:])
        return root
