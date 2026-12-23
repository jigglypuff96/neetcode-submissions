class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}
        def dfs(remainS):
            if remainS == '':
                return True
            if remainS in memo:
                return memo[remainS]
            for word in wordDict:
                n = len(word)
                if remainS[:n] == word:
                    if dfs(remainS[n:]):
                        memo[remainS[n:]] = True
                        return True
            memo[remainS] = False
            return False

        return dfs(s)
            