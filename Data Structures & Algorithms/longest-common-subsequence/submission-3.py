class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        n1, n2 = len(text1), len(text2)
        dp = {}
        def helper(index1, index2):
            if index1 >=n1 or index2 >= n2:
                return 0
            if (index1, index2) in dp:
                return dp[(index1, index2)]
            if text1[index1] == text2[index2]:
                dp[(index1, index2)] = 1 + helper(index1+1, index2+1)
            else:
                dp[(index1, index2)] = max(helper(index1+1,index2), helper(index1,index2+1))
            return dp[(index1, index2)]
        return helper(0,0)