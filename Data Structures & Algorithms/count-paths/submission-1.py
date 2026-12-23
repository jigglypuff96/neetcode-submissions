class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[-1]*n for _ in range(m)]
        dp[0][0] = 1
        def helper(i,j):
            if 0<=i<m and 0<=j<n:
                if dp[i][j] != -1:
                    return dp[i][j]
                else:
                    dp[i][j] = helper(i-1,j) + helper(i,j-1)
                    return dp[i][j]
            else:
                return 0
        return helper(m-1,n-1)

