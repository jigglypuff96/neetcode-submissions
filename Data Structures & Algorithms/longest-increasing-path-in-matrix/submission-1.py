class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        '''
        👉 memo 的 key 必须唯一决定 dfs 的返回值
        '''
        rows, cols = len(matrix),len(matrix[0])
        directions = [(1,0), (0,1),(-1,0),(0,-1)]
        maxi = 0
        memo = {}
        def dfs(i,j):
            if (i,j) in memo: #写了memo要记得用啊！
                return memo[(i,j)]
            maximum = 1
            if 0<=i<rows and 0<=j<cols:
                for dx,dy in directions:
                    nx,ny = i +dx, j+dy

                    if  0<=nx<rows and 0<=ny<cols and matrix[nx][ny] > matrix[i][j]:
                        maximum = max(maximum, 1+ dfs(nx,ny))
            memo[(i,j)] = maximum
            return memo[(i,j)]
        for i in range(rows):
            for j in range(cols):
                maxi = max(maxi, dfs(i,j))
        return maxi
            
                    