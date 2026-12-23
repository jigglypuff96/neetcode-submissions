class Solution:
    # 3. 问题在设置memory 不知道 大小，因为 不能放在climbStairs里面 那个n会变，所以我的理解是 看题目的constraint n<=45
    memory = [-1]*(45+1) # 7. index 要弄对，n是多少个，就要有n+1个位置
    memory[0] = 1 
    def climbStairs(self, n: int) -> int:
        # 两种做法：从结尾看开头 和 从开头看结尾
        # 方法一：结尾推开头
        # 1. 但是需要base case
        # 2. 但事实证明这种方法容易 tle 所以必须要存储记忆
        
        # 4. 那有了memory 这些basecase也可以 comment掉了
        # if n == 0:
        #     return 1
        # if n <0:
        #     return 0
        # 5. 换成简单的
        if n < 0:
            return  0
            # 6. 这里必须要 return 0 不然就会 return 'NoneType'
        if self.memory[n] != -1:
            return self.memory[n]
        self.memory[n] = self.climbStairs(n-1) + self.climbStairs(n-2)
        return self.memory[n]