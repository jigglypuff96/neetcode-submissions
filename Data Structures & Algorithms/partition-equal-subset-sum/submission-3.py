class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)
        half = total/2
        if total %2:
            return False
        nums = sorted(nums)
        dp = {}
        n = len(nums)
        def helper(index, remain):
            if index >=n or nums[index] > remain:
                return False
            if nums[index] == remain:
                return True
            if (index, remain) in dp:
                return dp[(index, remain)]
            dp[(index, remain)] = helper(index+1, remain - nums[index]) or helper(index+1, remain)
            return dp[(index, remain)]
        return helper(0,half)
