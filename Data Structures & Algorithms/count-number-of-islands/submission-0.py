class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        rows, cols = len(grid), len(grid[0])
        res = 0
        def dfs(i,j):
            if i < 0 or i >=rows or j < 0 or j >= cols:
                return
            if grid[i][j] == '.' or grid[i][j] == '0':
                return
            if grid[i][j] == '1':
                grid[i][j] = '.'
                dfs(i+1,j)
                dfs(i,j+1)
                dfs(i-1,j)
                dfs(i,j-1)
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == '.' or grid[i][j] == '0':
                    continue
                if grid[i][j] == '1':
                    dfs(i,j)
                    res += 1
        return res
                
