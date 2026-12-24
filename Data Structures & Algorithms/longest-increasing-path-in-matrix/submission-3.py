class Solution:
    def longestIncreasingPath(self, matrix: List[List[int]]) -> int:
        m,n = len(matrix), len(matrix[0])
        dp = [[-1]*n for _ in range(m)]
        directions = [(1,0),(-1,0),(0,1),(0,-1)]
        def isMin(x,y):
            res = True
            for dx,dy in directions:
                nx,ny = x+dx, y+dy
                if 0<=nx<m and 0<=ny<n:
                    res = res and matrix[x][y] <= matrix[nx][ny] # 这里 不要忘了 等于！！！！
                    if not res:
                        return res
            return res

        def isMax(x,y):
            res = True
            for dx,dy in directions:
                nx,ny = x+dx, y+dy
                if 0<=nx<m and 0<=ny<n:
                    res = res and matrix[x][y] >= matrix[nx][ny] # 这里 不要忘了 等于！！！！
                    if not res:
                        return res
            return res
        
        zeroDegree = []
        for i in range(m):
            for j in range(n):
                if isMin(i,j):
                    # dp[i][j] = 0
                    zeroDegree.append([i,j])
        # # 不知道怎么dp 只能想出 bfs 我感觉dp的话真的不知道 怎么存储状态肯定会tle #哈哈哈结果根本本来就不用 dfs
        # queue = zeroDegree
        # while queue:
        #     nextQueue = []
        #     for x,y in queue:
        #         for dx,dy in directions:
        #             nx,ny = x+dx, y+dy
        #             if 0<=nx<=m and 0<=ny<=n:
        #                 if dp[nx][ny] == -1 or dp[nx][ny] < dp[x][y] + 1:
        #                     dp[nx][ny] = dp[x][y] + 1
        #                     nextQueue.
        
        def helper(x,y):
            if isMax(x,y):
                dp[x][y] = 1
                return 1
            if dp[x][y] != -1:
                return dp[x][y]
            res = 0
            for dx,dy in directions:
                nx,ny = x+dx, y+dy
                if 0<=nx<m and 0<=ny<n:
                    if matrix[nx][ny] > matrix[x][y]:
                        res = max(res, 1 + helper(nx,ny))
            dp[x][y] = res
            return dp[x][y]
        result = 0
        for zerox, zeroy in zeroDegree:
            result = max(result, helper(zerox, zeroy))
        return result


        
        
                