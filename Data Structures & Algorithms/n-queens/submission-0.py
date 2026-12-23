class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        N = n
        board = [['.'] * N for _ in range(N)]
        res = []
        
        def isQueen(i, j, board):
            for colx in range(N):
                if colx != j and board[i][colx] == 'Q':
                    return False

            for rowx in range(N):
                if rowx != i and board[rowx][j] == 'Q':
                    return False

            upperLeft = 1
            while i - upperLeft >= 0 and j - upperLeft >= 0:
                if board[i - upperLeft][j - upperLeft] == 'Q':
                    return False
                upperLeft += 1

            upperRight = 1
            while i - upperRight >= 0 and j + upperRight < N:
                if board[i - upperRight][j + upperRight] == 'Q':
                    return False
                upperRight += 1

            lowerLeft = 1
            while i + lowerLeft < N and j - lowerLeft >= 0:
                if board[i + lowerLeft][j - lowerLeft] == 'Q':
                    return False
                lowerLeft += 1

            lowerRight = 1
            while i + lowerRight < N and j + lowerRight < N:
                if board[i + lowerRight][j + lowerRight] == 'Q':
                    return False
                lowerRight += 1

            return True
        
        def dfs(row, queenNum, currBoard):
            nonlocal res

            if queenNum == N:
                res.append(["".join(eachRow) for eachRow in currBoard])
                return

            if row >= N:
                return

            for col in range(N):
                if isQueen(row, col, currBoard):
                    currBoard[row][col] = 'Q'
                    dfs(row + 1, queenNum + 1, currBoard)
                    currBoard[row][col] = '.'

        dfs(0, 0, board)
        return res