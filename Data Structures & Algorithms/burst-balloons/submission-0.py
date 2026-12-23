class Solution:
    def maxCoins(self, nums: List[int]) -> int:
        # 完全不会 
        nums = [1] + nums + [1]   # 加边界
        memo = {}

        def dfs(left, right):
            if left + 1 == right: #因为边界是不打的，所以代表这个就是没有中间任何可打的抢矿
                return 0

            if (left, right) in memo:
                return memo[(left, right)]

            res = 0

            for k in range(left + 1, right):
                coins = (
                    dfs(left, k) +
                    dfs(k, right) +
                    nums[left] * nums[k] * nums[right]
                )
                res = max(res, coins)

            memo[(left, right)] = res
            return res

        return dfs(0, len(nums) - 1) # left （index 0 ）和 right (index 新 nums len -1) 本身不打