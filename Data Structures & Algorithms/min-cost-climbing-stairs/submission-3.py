class Solution:
    #1.
    memory = [float("Inf")]*(100+1)
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # 好做不出 topdown 我们来尝试 bottom up
        self.memory[0] = cost[0]
        self.memory[1] = cost[1]
        n = len(cost)
        # 3. 加一条 就是要给最后一步也加一个cost = 0
        cost.append(0)
        for i in range(2,n+1):
            self.memory[i] = cost[i] + min(self.memory[i-1], self.memory[i-2])
        return self.memory[n]
