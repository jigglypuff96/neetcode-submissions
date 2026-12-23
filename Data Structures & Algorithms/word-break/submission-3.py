class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        n = len(s)
        dp = [2]* n
        wordDict = sorted(wordDict)
        def helper(index):
            if index >= n:
                return True
            if dp[index] !=2:
                return dp[index]
            res = False
            for word in wordDict:
                if index + len(word) <= n and s[index:index+len(word)] == word:
                    # print("match!")
                    res = res or helper(index + len(word))
                    if res:
                        break
            dp[index] = res
            return dp[index]
        return helper(0)
            