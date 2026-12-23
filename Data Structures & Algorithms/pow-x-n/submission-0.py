class Solution:
    def myPow(self, x: float, n: int) -> float:
        if n < 0:
            return 1/self.myPow(x,-n)
        if n % 2 == 1:
            return x * self.myPow(x,n-1)
        if n // 2 ==0:
            if n == 0:
                return 1
            else:
                return x
        return self.myPow(x, n//2) * self.myPow(x, n//2)
        