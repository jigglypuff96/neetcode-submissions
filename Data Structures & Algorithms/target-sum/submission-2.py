class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        dp = {}
        def helper(index,targetRemain):
            if (index, targetRemain) in dp:
                return dp[(index, targetRemain)]
            if targetRemain == 0 and index == n:
                return 1
            if index >= n:
                return 0
            dp[(index, targetRemain)] = helper(index + 1, targetRemain + nums[index]) + helper(index + 1, targetRemain - nums[index])
            return dp[(index, targetRemain)]
        return helper(0,target)