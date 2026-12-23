class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        # two base conditions 为一组 这样 如果一整组里都没有一个 polygen 那后面更不可能有了就可以early return里了
        dp = [[False]*n for _ in range(n)]
        sets = n//2
        remainder = n %2
        palindrome = ""
        for multiplier in range(sets):
            exist = False
            for i in [1,2]:
                interval = multiplier * 2 + i
                for j in range(n - interval+1):
                    if interval == 1:
                        dp[j][j] = True
                        palindrome = s[j]
                        exist = True
                    elif interval == 2:
                        dp[j][j+interval-1] = s[j]==s[j+interval-1]
                        if dp[j][j+interval-1]:
                            palindrome = s[j:j+interval]
                            exist = True
                    else:
                        dp[j][j+interval-1] = dp[j+1][j+interval-1-1] and s[j]==s[j+interval-1]
                        if dp[j][j+interval-1]:
                            palindrome = s[j:j+interval]
                            exist = True
            if not exist:
                return palindrome
        if remainder:
            if n > 2:
                dp[0][n-1] = dp[1][n-2] and s[0]==s[n-1]
                if dp[0][n-1]:
                    palindrome = s
            else:
                return s
        return palindrome


