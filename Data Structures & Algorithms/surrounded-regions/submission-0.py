class Solution:
    def solve(self, board: List[List[str]]) -> None:
        '''
        从边界 O 出发，能连到的 O 都不能变 X
        剩下没被标记的 'O'，才是被 'X' 包围的区域。
        '''
        rows, cols = len(board), len(board[0])
        q = deque()

        def add(r, c):
            if board[r][c] == 'O':
                board[r][c] = 'T'
                q.append((r, c))

        for r in range(rows):
            add(r, 0)
            add(r, cols - 1)

        for c in range(cols):
            add(0, c)
            add(rows - 1, c)

        directions = [(0,1), (1,0), (0,-1), (-1,0)]

        while q:
            r, c = q.popleft()

            for dr, dc in directions:
                nr, nc = r + dr, c + dc

                if (
                    0 <= nr < rows and
                    0 <= nc < cols and
                    board[nr][nc] == 'O'
                ):
                    board[nr][nc] = 'T'
                    q.append((nr, nc))

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == 'T':
                    board[r][c] = 'O'