class Solution:
    def change(self, amount: int, coins: List[int]) -> int:
        # # of combinations
        n = len(coins)
        memo = {}
        def dfs(i,remain):
            if remain == 0:
                return 1
            if remain < 0:
                return 0
            if (i,remain) in memo:
                return memo[(i,remain)]
            res = 0
            for j in range(i,n):
                res += dfs(j,remain-coins[j])
            memo[(i,remain)] = res
            return memo[(i,remain)]
        return dfs(0,amount)