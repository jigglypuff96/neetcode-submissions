class Solution:
    def multiply(self, num1: str, num2: str) -> str:
        m, n = len(num1), len(num2)

        # 最多 m + n 位
        res = [0] * (m + n)

        # 从右往左乘（模拟竖式）
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):

                mul = int(num1[i]) * int(num2[j])

                # 两个关键位置
                p2 = i + j + 1   # 当前位（个位）
                p1 = i + j       # 进位位置

                # 当前值 + 已有值
                sum_ = mul + res[p2]

                # 放个位
                res[p2] = sum_ % 10

                # 放进位
                res[p1] += sum_ // 10

        # 转成字符串并去掉前导0
        result = ''.join(map(str, res)).lstrip('0')

        return result if result else "0"