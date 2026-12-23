class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        q = deque()
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 2:
                    q.append((i,j))
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        res = 0
        while q:
            currentlevel = q
            q = deque()
            while currentlevel:
                rottenx,rotteny = currentlevel.popleft()
                for dx,dy in directions:
                    nx,ny = rottenx + dx, rotteny + dy
                    if 0<=nx<rows and 0<=ny<cols and grid[nx][ny] ==1: #只感染还是1的，不然会重复！！！
                        grid[nx][ny] = 2
                        q.append((nx,ny))
            res += 1
                
        for i in range(rows):
            for j in range(cols):
                if grid[i][j] == 1:
                    return -1
        return max(0,res-1)