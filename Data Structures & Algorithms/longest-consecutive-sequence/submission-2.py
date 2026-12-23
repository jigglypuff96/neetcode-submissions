class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        nums.sort()
        print (nums)
        result = 1
        consecutive = 1
        for i in range(1,len(nums)):
            if nums[i] - 1 == nums[i-1]:
                consecutive += 1
                if consecutive > result:
                    result = consecutive
            elif nums[i] == nums[i-1]:
                continue
            else:
                consecutive = 1
        return result