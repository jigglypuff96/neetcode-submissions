class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        # top down
        n1, n2 = len(word1), len(word2)
        dp = {}
        def helper(i,j):
            if j >= n2:
                return n1 - i
            if i >= n1:
                return n2 - j
            if (i,j) in dp:
                return dp[(i,j)]
            res = min(1 + helper(i+1, j), 1 + helper(i+1, j+1), 1+ helper(i,j+1))
            if word1[i] == word2[j]:
                res = min(res, helper(i+1,j+1))
            dp[(i,j)] = res
            return dp[(i,j)]
        return helper(0,0)
            
