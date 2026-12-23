class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m,n = len(matrix), len(matrix[0])
        l,r = 0, m*n - 1

        while l <= r:
            middle = (l + r) // 2
            row = middle//n
            col = middle%n
            val = matrix[row][col]
            if val == target:
                return True
            elif val < target:
                l = middle + 1
            else:
                r = middle - 1
        return False