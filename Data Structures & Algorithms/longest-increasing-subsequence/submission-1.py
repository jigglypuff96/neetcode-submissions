class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = {}
        n = len(nums)
        def helper(number, index):
            if index >=n :
                return 0
            if (number,index) in dp:
                return dp[(number,index)]
            if nums[index] >number:
                dp[(number,index)] = max(helper(number,index+1), 1 + helper(nums[index],index+1))
            else:
                dp[(number, index)] = helper(number,index+1)
            return dp[(number, index)]
        return helper(-1001,0)