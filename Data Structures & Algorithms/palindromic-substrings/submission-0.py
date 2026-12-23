class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        dp = [[0]*n for _ in range(n)]
        for length in range(1,n+1):
            for i in range(0,n-length+1):
                j = i + length - 1
                if s[i] == s[j] and (length <= 2 or dp[i+1][j-1]):
                    dp[i][j] = 1
        return sum(sum(row) for row in dp)