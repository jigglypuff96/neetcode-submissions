class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:
        # 直接看答案 ij -> ji 再每行 reverse
        n = len(matrix)

        # Step 1: transpose
        for i in range(n):
            for j in range(i + 1, n):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]

        # Step 2: reverse each row
        for row in matrix:
            row.reverse()