class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        #这题的重点在于 只有0才要重启
        res = nums[0]
        curMax =1
        curMin =1
        for i in nums:
            candidates = (i, i*curMax, i*curMin)
            curMax, curMin = max(candidates), min(candidates)
            res = max(res, curMax)
        return res