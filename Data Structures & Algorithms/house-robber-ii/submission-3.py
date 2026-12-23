class Solution:
    def rob(self, nums: List[int]) -> int:
        # 我的思路 就是 偷了第一家 最后一家就不能偷
        # 那就要用 二维的dp但是不要怕 维度只是代表状态
        # dp[i][0] 和 dp[i][1] 分别代表 nums[:i+1] 不偷第一家 和 偷第一家的最大值
        # 但是无论如何 思路的重点都是 能不能偷第一家 都是状态区分的核心 所以 得分！
        n = len(nums)
        dp = [[0] * 2 for _ in range(n)]
        dp[0][0] = 0
        dp[0][1] = nums[0]
        
        if n == 1:
            return nums[0]

        dp[1][0] = nums[1]
        dp[1][1] = nums[0] 
        for i in range(2,n):
            dp[i][0] = max(nums[i] + dp[i-2][0], dp[i-1][0])
            if i==n-1:
                dp[i][1] = dp[i-1][1]
            else:
                dp[i][1] = max(nums[i] + dp[i-2][1], dp[i-1][1])
        return max(dp[n-1][0],dp[n-1][1])
        

