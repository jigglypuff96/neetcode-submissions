class Solution:
    def climbStairs(self, n: int) -> int:
        options = [0]*(n+1)
        options[1] = 1
        if n == 1:
            return options[1]
        options[2] = 1 + options[1]
        if n == 2:
            return options[2]
        for i in range(3,n+1):
            options[i] = options[i-1] + options[i-2]
        return options[-1]
