class Solution:
    def rob(self, nums: List[int]) -> int:
        #就像前一种方法说的一样 这道题核心就是两个state 分开算
        #那么就是可以 变成两个house rubber，一个是 1~n-1, 另一个是2～n
        def houserubberNonCyclic(cutnums):
            n = len(cutnums)
            if n <=2: 
                return max(cutnums)
            prevMax,neighborMax = cutnums[0],cutnums[1]
            for i in range(2,n):
                curr = cutnums[i] + prevMax
                prevMax, neighborMax = max(prevMax,neighborMax), curr
            return max(prevMax, neighborMax)
        if len(nums) <=2:
            return max(nums)
        return max(houserubberNonCyclic(nums[:-1]), houserubberNonCyclic(nums[1:]))
