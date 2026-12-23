class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mini, maxi = 1,1
        res = -float("Inf")
        for num in nums:
            
            maxi, mini = max(num*mini, num*maxi, num), min(num*mini, num*maxi, num)
            res = max(maxi,res)
        return res