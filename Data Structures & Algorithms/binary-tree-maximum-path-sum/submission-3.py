class Solution:

    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        maxi = -float("inf")
        def dfs(root):
            nonlocal maxi
            if not root:
                return 0
            # We use max(0, ...) because a negative path sum should not be included
            left = max(0, dfs(root.left))
            right = max(0, dfs(root.right))
            maxi = max(maxi, root.val + left + right)
            return root.val + max(left, right)
        
        dfs(root)
        return maxi