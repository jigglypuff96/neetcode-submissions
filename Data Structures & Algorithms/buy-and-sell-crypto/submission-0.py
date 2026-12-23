class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        res=0
        mini = 100
        for i in prices:
            # print ("i = ", i)
            res = max(res, i-mini)
            if i < mini:
                mini = i
            # print ("mini = ", mini)
        return res