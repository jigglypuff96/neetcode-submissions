class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        res = []
        totalCount = len(nums)
        nums.sort()
        def backtrack(start, curr):
            # print ("start = ", start, ", curr = ", curr)
            res.append(curr[:])
            if start >= totalCount:
                # print("hi")
                return
            for i in range(start, totalCount):
                if i >= start + 1:
                    if nums[i] == nums[i-1]:
                        continue
                curr.append(nums[i])
                backtrack(i+1, curr)
                curr.pop()
        backtrack(0, [])
        return res