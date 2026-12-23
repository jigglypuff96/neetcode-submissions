class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        memo = {}
        def dfs(i,j):
            if j >= len(t):
                return 1
            if i >= len(s):
                return 0
            if (i,j) in memo:
                return memo[(i,j)]
            # 不用 s[i]
            res = dfs(i + 1, j)

            # 用 s[i]
            if s[i] == t[j]:
                res += dfs(i + 1, j + 1) #注意这里是 += 哦！

            memo[(i,j)] = res
            return memo[(i,j)]
        return dfs(0,0)
