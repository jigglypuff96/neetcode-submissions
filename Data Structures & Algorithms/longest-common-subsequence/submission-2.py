class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        '''
        dfs(i, j) = 从 text1[i:] 和 text2[j:] 开始的 LCS 长度

        👉 这个函数本身就保证：

        返回的一定是“最优解”


        ✅ 情况1：当前字符相等
        if text1[i] == text2[j]:

        比如：

        text1[i] = 'a'
        text2[j] = 'a'

        👉 这时候你一定要用这个字符！

        为什么？

        因为：

        👉 如果你不用它，你只会更差，不会更好

        ❌ 情况2：字符不相等
        else:

        比如：

        text1[i] = 'a'
        text2[j] = 'b'

        👉 这时候你不能同时用两个字符

        所以你有两个选择：

        1️⃣ 跳过 text1[i]
        2️⃣ 跳过 text2[j]

        👉 所以：

        return max(
            dfs(i+1, j),
            dfs(i, j+1)
        )
        🎯 为什么不用“最后再 max 一下”？

        因为：

        👉 每个 dfs(i, j) 本身就已经返回：

        “从这里开始的最优解”
        '''
        maxi = 0
        memo = {}
        def dfs(i,j):
            if i == len(text1) or j == len(text2):
                return 0
            if (i,j) in memo:
                return memo[(i,j)]
            if text1[i] == text2[j]:
                memo[(i,j)] = 1 + dfs(i+1, j+1)
            else:
                memo[(i,j)] = max(dfs(i+1, j), dfs(i, j+1))
            return memo[(i,j)]
            
        
        return dfs(0,0)       
            
