class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        memo = {}
        def dfs(buyIn,i):
            if i >= len(prices):
                return 0
            if (buyIn, i) in memo:
                return memo[(buyIn, i)]
            if buyIn == None:
                memo[(buyIn, i)] = max(dfs(prices[i],i+1), dfs(buyIn,i+1))
                return memo[(buyIn, i)]
            memo[(buyIn, i)] = max(prices[i] - buyIn + dfs(None,i+2), dfs(buyIn,i+1))
            return memo[(buyIn, i)]

        return dfs(None,0)