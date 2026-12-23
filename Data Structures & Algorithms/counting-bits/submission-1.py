class Solution:
    def countBits(self, n: int) -> List[int]:
        '''
        这句是 Counting Bits 的经典 DP：

res[i] = res[i >> 1] + (i & 1)

意思是：

i 的 1 的个数 = i // 2 的 1 的个数 + i 最后一位是不是 1

举例：

i = 13
13 = 1101

i >> 1 就是右移一位：

1101 >> 1 = 110

也就是：

13 >> 1 = 6

现在看：

13: 1101
6 :  110

你会发现：

13 比 6 只多了最后一位 1。

所以：

ones(13) = ones(6) + 1

也就是：

res[13] = res[6] + 1
        '''
        res = [0] * (n+1)
        for i in range(1,n+1):
            res[i] = res[i>>1] + (i&1)
        return res