class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # top 是超过
        dp = [float("Inf")]*len(cost)
        dp[0],dp[1] = cost[0],cost[1]
        for i in range(2,len(cost)):
            dp[i] = min(dp[i-1], dp[i-2]) + cost[i]
        return min(dp[-1],dp[-2])
