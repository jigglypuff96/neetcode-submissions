class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        # 本体其实根本不需要检查 a分成的substring 和b分成的substring 是否最多差1， 因为肯定是这样的。。。。

        if len(s1) + len(s2) != len(s3):
            return False

        memo = {}

        def dfs(i, j):
            k = i + j

            if k == len(s3):
                return True

            if (i, j) in memo:
                return memo[(i, j)]

            ans = False

            if i < len(s1) and s1[i] == s3[k]:
                ans = ans or dfs(i + 1, j)

            if j < len(s2) and s2[j] == s3[k]:
                ans = ans or dfs(i, j + 1)

            memo[(i, j)] = ans
            return ans

        return dfs(0, 0)


