class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        #写完bottomup 感觉确实好像可以写一下 optimized bottom up
        #好像也可以只存两个value
        n = len(cost)
        cost.append(0) # 愈发感觉这才是这道题的精髓
        prev1,prev2 = cost[0],cost[1]
        for i in range(2,n+1):
            # print(i)
            curr = min(prev1,prev2) + cost[i]
            prev1,prev2 = prev2,curr
            # print (prev1,prev2)
        return prev2