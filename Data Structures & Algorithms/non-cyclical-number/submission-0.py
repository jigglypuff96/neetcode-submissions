class Solution:
    def isHappy(self, n: int) -> bool:
        seen = set()

        while n != 1:
            if n in seen:
                return False
            seen.add(n)

            # 计算各位平方和
            n = sum(int(d) ** 2 for d in str(n))

        return True