class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total = sum(nums)

        if total % 2:
            return False

        half = total // 2
        memo = {}

        def dfs(remainList, sumNow):
            if sumNow == half:
                return True
            if sumNow > half:
                return False
            if not remainList:
                return False

            key = (tuple(remainList), sumNow)
            '''
            memo 只记 remainList 不够

            你还需要记 sumNow。

            同一个 remainList，不同的 sumNow，答案可能不同。
            '''
            if key in memo:
                return memo[key]

            for i in range(len(remainList)):
                if dfs(remainList[:i] + remainList[i+1:], sumNow + remainList[i]):
                    memo[key] = True # 注意这里key 是 remainList，而不是remainList[:i] + remainList[i+1:]
                    return True

            memo[key] = False
            return False

        return dfs(nums, 0)