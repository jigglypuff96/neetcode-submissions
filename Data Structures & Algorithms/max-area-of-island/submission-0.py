class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        
        def dfs(i,j):
            nonlocal islandlength
            if i < 0 or i >= rows or j < 0 or j >= cols:
                return
            if grid[i][j] != 1:
                return
            if grid[i][j] == 1:
                islandlength += 1
                grid[i][j] = 2
                dfs(i+1,j)
                dfs(i,j+1)
                dfs(i-1,j)
                dfs(i,j-1)
        res = 0
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    islandlength = 0
                    dfs(i,j)
                    res = max(res,islandlength)
        return res
                    