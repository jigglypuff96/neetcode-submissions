class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        #这个真的和乘法那个我都不会 
        cur = nums[0]
        res = nums[0]
        for i in range(1,len(nums)):
            cur = max(nums[i], cur + nums[i])
            res = max(res, cur)
        return res