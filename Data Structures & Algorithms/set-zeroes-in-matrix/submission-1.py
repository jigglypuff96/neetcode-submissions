class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        m = len(matrix)
        n = len(matrix[0])

        '''
        👉 Step 3 / 4：

        ✔️ 可以互换（读不同标记）

        👉 Step 5 / 6：

        ✔️ 可以互换（只影响第一行列）

        👉 ❗但：

        Step 5 / 6 必须最后做，因为它们会破坏标记信息
        '''

        # 1. 先记录第一行 / 第一列原本有没有 0
        first_row_zero = False
        first_col_zero = False

        for j in range(n):
            if matrix[0][j] == 0:
                first_row_zero = True

        for i in range(m):
            if matrix[i][0] == 0:
                first_col_zero = True

        # 2. 用第一行 / 第一列做标记
        # 注意：从 1 开始，不碰第一行第一列
        for i in range(1, m):
            for j in range(1, n):
                if matrix[i][j] == 0:
                    matrix[i][0] = 0   # 标记第 i 行
                    matrix[0][j] = 0   # 标记第 j 列

        # 3. 根据第一列的标记，清零每一行
        for i in range(1, m):
            if matrix[i][0] == 0:
                for j in range(n):
                    matrix[i][j] = 0

        # 4. 根据第一行的标记，清零每一列
        for j in range(1, n):
            if matrix[0][j] == 0:
                for i in range(m):
                    matrix[i][j] = 0

        # 5. 最后处理第一行
        if first_row_zero:
            for j in range(n):
                matrix[0][j] = 0

        # 6. 最后处理第一列
        if first_col_zero:
            for i in range(m):
                matrix[i][0] = 0

        