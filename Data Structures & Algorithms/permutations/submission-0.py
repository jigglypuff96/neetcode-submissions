class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        self.res = []
        totalCount = len(nums)
        self.backtracking ([],nums, [False]*totalCount)
        return self.res

    def backtracking(self, currList, nums, used):
        if len(currList) == len(nums):
            self.res.append(currList[:]) #注意 要这样shallow copy, 等价于 list(currList), 或者 currList.copy()
            return 
        for i in range(len(nums)):
            if not used[i]:
                currList.append(nums[i])
                used[i] = True
                self.backtracking(currList, nums, used)
                currList.pop()
                used[i] = False
        

