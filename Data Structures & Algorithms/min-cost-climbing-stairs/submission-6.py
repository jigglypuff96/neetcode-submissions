class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        #原来是分已付费和未付费两种状态。。。。
        # 我这回先尝试 bottomup吧。。。 反正top down 之前已付费 也没做出来
        #等一下 这个感觉 bottomup好像无法区分 已付费和未付费
        #等一下好像又可以
        n = len(cost)
        cost.append(0)
        for i in range (2,n+1):
            cost[i] += min(cost[i-1], cost[i-2])
        return cost[n]
            