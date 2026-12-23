
class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        n = len(nums)
        leftMax = [0] *n 
        rightMax = [0] * n 
        leftMax[0] = nums[0]
        rightMax[n-1] = nums[n-1]
        for i in range(1,n):
            if i %k == 0:
                leftMax[i] = nums[i]
            else:
                if i - 1 >= 0:
                    leftMax[i] = max(nums[i], leftMax[i-1])
                
        for i in range(n-2, -1, -1):
            if i % k == k-1:
                rightMax[i] = nums[i]
            else:
                rightMax[i] = max(rightMax[i+1], nums[i])
        res = [0] *(n-k+1)
        for i in range (n-k+1):
            res[i] = max(rightMax[i], leftMax[i+k-1])
        return res
            
