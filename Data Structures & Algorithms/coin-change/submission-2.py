class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins = sorted(coins, reverse = True)
        n = len(coins)
        print (coins)
        res = 0
        dp = {}
        def helper(coinIndex, amountRemain):
            # print ("coinIndex = ", coinIndex, " amountRemain = ", amountRemain)
            if (coinIndex, amountRemain) in dp:
                # print ("already there,  dp[(coinIndex, amountRemain)] = ", )
                return dp[(coinIndex, amountRemain)]
            if amountRemain > 0 and coinIndex >=n:
                dp[(coinIndex, amountRemain)] = float("Inf")
                # print ("failed, 0")
                return dp[(coinIndex, amountRemain)]
            if amountRemain == 0:
                dp[(coinIndex, amountRemain)] = 0
                # print ("succeed, 1")
                return 0


            if coins[coinIndex] <= amountRemain:
                dp[(coinIndex, amountRemain)] = min(1 + helper(coinIndex, amountRemain - coins[coinIndex]), helper(coinIndex+1, amountRemain))
            else:
                dp[(coinIndex, amountRemain)] = helper(coinIndex+1, amountRemain)
            # print ("normal, dp[(coinIndex, amountRemain)] = ", dp[(coinIndex, amountRemain)])
            return dp[(coinIndex, amountRemain)]
        res = helper(0, amount)
        return -1 if res == float("Inf") else res
            
                