class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:
        n = len(nums)
        memo = {}
        def dfs(i, total, path):
            # print (i,path)
            if total == target and i >= n:
                # print ("Sucess", path)
                return 1
            if i >= n:
                return 0
            if (total,i) in memo:
                return memo[(total,i)]
            res = 0
            # print ("path = ",path)
            res += dfs(i+1, total + nums[i], path + ["+" + str(nums[i])])
            res += dfs(i+1, total - nums[i], path + ["-" + str(nums[i])])
            memo[(total,i)] = res
            return memo[(total,i)]
        return dfs(0,0, [])
