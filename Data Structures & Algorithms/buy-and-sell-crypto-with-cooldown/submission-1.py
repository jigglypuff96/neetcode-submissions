class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = {}
        def helper(today,prevSellDay):
            if today >= n:
                return 0
            if (today,prevSellDay) in dp:
                return dp[(today,prevSellDay)]
            if prevSellDay == float("Inf"):
                dp[(today,prevSellDay)] = max(prices[today] + helper(today+1, today), helper(today+1, prevSellDay))
            elif today > prevSellDay + 1:
                dp[(today,prevSellDay)] = max(-prices[today] + helper(today+1, float("Inf")), helper(today+1,prevSellDay))
            else:
                dp[(today,prevSellDay)] = helper(today+1,prevSellDay)
            return dp[(today,prevSellDay)]
        return helper(0,-2)
    