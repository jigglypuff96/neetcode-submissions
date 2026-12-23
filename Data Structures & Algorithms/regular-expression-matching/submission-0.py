class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        """
        看答案才会: 
        * 的意思是：

        前面的字符出现 0 次或多次
        """
        m,n = len(s),len(p)
        memo = {}
        def dfs(i,j):
            if j ==n:
                return i ==m
            if (i,j) in memo:
                return memo[(i,j)]
            match = i< m and (s[i] == p[j] or p[j] == '.')
            if (j + 1) < n and p[j+1] == '*':
                memo[(i,j)] = dfs(i, j + 2) or (match and dfs(i+1,j))
                return memo[(i,j)]
            # 如果并不是后面一位是* ，就可以考虑当前的比较了
            if match:
                memo[(i,j)] = dfs(i+1,j+1)
            else:
                memo[(i,j)] = False
            return memo[(i,j)]
        return dfs(0,0)
