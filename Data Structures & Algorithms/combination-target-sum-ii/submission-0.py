class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        print(candidates)
        res = []
        totalAmount = len(candidates)
        def backtracking(start, target, currList):
            # print (start, target, currList)
            if target == 0:
                res.append(currList)
                return
            # 这个检验index一定要在查target是否达标之后
            # 因为有的时候真的已经到结尾了，要检查的下一个根本不存在，但这个时候也达到目标了，所以要先检查target是否满足0
            if start >= totalAmount:
                return
            for i in range(start,totalAmount):
                if i >= start + 1 and candidates[i] == candidates[i-1]:
                    continue
                if candidates[i] > target:
                    continue
                # print (currList)
                backtracking(i+1, target - candidates[i], currList + [candidates[i]])
        backtracking(0, target, [])
        return res
