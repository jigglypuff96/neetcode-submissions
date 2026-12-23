class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        sorted_nums_with_index = []
        for i, num in enumerate(nums):
            sorted_nums_with_index.append([num,i])
        sorted_nums_with_index.sort()
        i,j = 0, len(nums)-1
        while i < j:
            a,b = sorted_nums_with_index[i][0], sorted_nums_with_index[j][0]
            if a + b == target:
                res = [sorted_nums_with_index[i][1], sorted_nums_with_index[j][1]]
                res.sort()
                return res
            elif a+b <target:
                i+=1
            elif a + b > target:
                j-=1
            