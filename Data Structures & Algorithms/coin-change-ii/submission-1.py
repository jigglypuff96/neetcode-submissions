class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        coins.sort()
        dp = {}
        n = len(coins)
        def helper(index,amountRemain):
            # print (index,amountRemain)
            if amountRemain == 0:
                return 1
            if amountRemain < 0 or index >= n: 
                return 0

            if (index,amountRemain) in dp:
                return dp[(index,amountRemain)]

            # dp[(index,amountRemain)] = helper(index+1, amountRemain - coins[index]) + helper(index+1, amountRemain) + helper(index, amountRemain - coins[index]) #这个是错的。第三种+第二种 = 第一种 所以重合了
            dp[(index,amountRemain)] = helper(index+1, amountRemain) + helper(index, amountRemain - coins[index])
            # print ("dp[(",index,",",amountRemain,")] = ", dp[(index,amountRemain)])
            return dp[(index,amountRemain)]
        return helper(0,amount)