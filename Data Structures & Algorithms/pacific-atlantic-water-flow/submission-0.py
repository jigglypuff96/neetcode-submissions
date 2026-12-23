class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])

        pacific = set()
        atlantic = set()

        pacificQ = deque()
        atlanticQ = deque()

        for j in range(cols):
            pacific.add((0, j))
            pacificQ.append((0, j))

            atlantic.add((rows - 1, j))
            atlanticQ.append((rows - 1, j))

        for i in range(1, rows):
            pacific.add((i, 0))
            pacificQ.append((i, 0))

            atlantic.add((rows - 1 - i, cols - 1))
            atlanticQ.append((rows - 1 - i, cols - 1))

        directions = [(0,1), (1,0), (0,-1), (-1,0)]

        while atlanticQ:
            x, y = atlanticQ.popleft()

            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if 0 <= nx < rows and 0 <= ny < cols:
                    if (nx, ny) not in atlantic:
                        if heights[nx][ny] >= heights[x][y]:
                            atlantic.add((nx, ny))
                            atlanticQ.append((nx, ny))

        while pacificQ:
            x, y = pacificQ.popleft()

            for dx, dy in directions:
                nx, ny = x + dx, y + dy

                if 0 <= nx < rows and 0 <= ny < cols:
                    if (nx, ny) not in pacific:
                        if heights[nx][ny] >= heights[x][y]:
                            pacific.add((nx, ny))
                            pacificQ.append((nx, ny))

        res = []

        for i in range(rows):
            for j in range(cols):
                if (i, j) in pacific and (i, j) in atlantic:
                    res.append([i, j])

        return res
