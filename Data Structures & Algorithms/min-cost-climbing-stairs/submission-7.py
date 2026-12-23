class Solution:
    #1. 感觉这个也肯定是会重复计算的？所以直接用memory
     # 这回length maximum 100，所以不用+1. 做错了一把 才回来看 发现得要跳过最后一个index才行。。 所以还是得+1
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # 这道题就不能像是climbing stairs那样 单纯的optimized 到 memory complexity也只是 O（1）了吧
        # 因为 得要比较各种情况的，而不是只要知道有几种情况？
        # 不知道这道题 怎么top down ，都选 你站在结局怎么看最小的，可能是到达的前两部里挑一个小的？好像也行哦 来试试
        #2.base

        n = len(cost)
        length = n
        memory = [float("Inf")] * (length+1)
        memory[0] = cost[0]
        memory[1] = cost[1]
        # 6.
        cost.append(0)
        def helper(n):
            #3. from the top
            if n < 0:
                return 0
            
            if memory[n] != float("Inf"):
                return memory[n]
            #4. 居然不是 加之前的cost 因为 我们起始就已经用了 起始位置的cost了，所以得要加到达位置的！！我怎么能脑子这么不清楚！！！
            # self.memory[n] = min(helper(n-1) + cost[n-1], helper(n-2) + cost[n-2])
            
            # # 5.做完另外两种解法重新回来了 我感觉是这里的问题
            # if n == length:
            #     current_cost = 0
            # else:
            #     current_cost = cost[n]
            # self.memory[n] = min(helper(n-1),helper(n-2)) + current_cost
            memory[n] = min(helper(n-1),helper(n-2)) + cost[n] #7.还是不对 我真的看不出错误在哪里了。。。。
            return memory[n]
        return helper(length)



        #
