class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)
        dp = [float("Inf")] * n
        dp[0] = 0
        for i in range(n):
            if dp[i] == float("Inf"):
                continue
            steps = nums[i]
            for delta in range(1,steps+1):
                j = delta + i
                if j < n:
                    dp[j] = min(dp[j], dp[i] + 1)
        return dp[n-1]
            