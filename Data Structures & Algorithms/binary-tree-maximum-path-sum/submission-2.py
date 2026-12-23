class Solution:
    def getMax(self, root: Optional[TreeNode]):
        if not root:
            return 0
        left = self.getMax(root.left)
        right = self.getMax(root.right)
        # A path extending to a parent can only take one child branch
        # We must ignore negative contributions by using max(0, ...)
        maxPath = root.val + max(0, left, right)
        return maxPath

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxi = -float("inf")
        def dfs(root):
            nonlocal maxi
            if not root:
                return
            # We use max(0, ...) because a negative path sum should not be included
            left = max(0, self.getMax(root.left))
            right = max(0, self.getMax(root.right))
            maxi = max(maxi, root.val + left + right)
            dfs(root.left)
            dfs(root.right)
        
        dfs(root)
        return maxi