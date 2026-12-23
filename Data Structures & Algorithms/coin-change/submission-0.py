class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        coins.sort()
        coins = coins[::-1]
        n = len(coins)
        memo = {}
        def dfs(remain):
            if remain == 0:
                return  0
            if remain < 0:
                return float("inf")

            if remain in memo:
                return memo[remain]
            res = float("inf")
            for coin in coins:
                res = min(res, 1 + dfs(remain - coin))

            memo[remain] = res
            return res
        ans = dfs(amount)
        return ans if ans != float("inf") else -1