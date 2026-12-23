class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        memo1 = [-1] * (len(nums)-1)
        memo2 = [-1] * (len(nums))
        def dfs1(i):
            if i >= (len(nums)-1):
                return 0
            if memo1[i] != -1:
                return memo1[i]
            memo1[i] = max(dfs1(i+1), nums[i] + dfs1(i+2))
            return memo1[i]
        def dfs2(i):
            if i >= (len(nums)):
                return 0
            if memo2[i] != -1:
                return memo2[i]
            memo2[i] =  max(dfs2(i+1), nums[i] + dfs2(i+2))
            return memo2[i]
        return max(dfs1(0), dfs2(1))