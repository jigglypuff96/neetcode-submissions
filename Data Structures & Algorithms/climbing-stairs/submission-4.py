class Solution:
    # 1. 感觉 这个方法 不是因为tle所以要搞个memory，而是因为必须有记录，不然堆叠不上去
    memory = [0]*(45+1)
    memory[0] = 1 
    
    def climbStairs(self, n: int) -> int:
        # 第二种方法 就是从开头 到结尾累计
        # 2. 为了方便 后面pattern式的计算 吧 memory[1] 也设置成1？？？ 不好 不需要这样
        for i in range(1,n+1): #3.注意是n+2， 因为最后要到 哦不对，错了！是n+1，最后到n就行了！
            if i == 1:
                self.memory[i] = self.memory[i-1]
            else:
                self.memory[i] = self.memory[i-1] + self.memory[i-2]
        return self.memory[n]
