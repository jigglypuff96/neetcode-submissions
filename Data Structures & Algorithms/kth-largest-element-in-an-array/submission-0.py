class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        cacheArray = [0] * 2001   # 下标 0~2000 对应值 -1000~1000
        
        for num in nums:
            cacheArray[num + 1000] += 1
        
        count = 0
        for i in range(2000, -1, -1):   # 从大到小找
            count += cacheArray[i]
            if count >= k:
                return i - 1000