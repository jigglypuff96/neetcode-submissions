class Solution:
    def numDecodings(self, s: str) -> int:
        # base case 就是 空的 “” 就是一种solution 也就是return 1 或者 遇到 substring[0] == 0 就废了 就是return 0
        # 然后具体 state 就是两个 一个是 占一个字符 一个是占两个字符
        n = len(s)
        dp = [-1]*n
        def helper(i):
            if i >= n:
                return 1
            if s[i] == "0":
                dp[i] = 0
                return dp[i]
            if dp[i] != -1:
                return dp[i]
            if int(s[i]) > 2 or (int(s[i]) == 2 and i+1 < n and int(s[i+1])> 6) or i+1 >=n:
                dp[i] = helper(i+1)
            else:
                dp[i] = helper(i+1) + helper(i+2)
            return dp[i]
        return helper(0)