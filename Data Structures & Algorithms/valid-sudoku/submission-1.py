class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        row,col = len(board), len(board[0])
        for i in range(row):
            rowset = set()
            rowcount = 0
            for j in range(col):
                if board[i][j] != ".":
                    rowcount+=1
                    rowset.add(board[i][j])
            if rowcount != len(rowset):
                return False
        for j in range(col):
            colset = set()
            colcount = 0
            for i in range(row):
                if board[i][j] != ".":
                    colcount+=1
                    colset.add(board[i][j])
            if colcount != len(colset):
                return False
        for i in range(0,row,3):
            for j in range(0,col,3):
                squareset = set()
                squarecount = 0
                for innerrow in range(3):
                    for innercol in range(3):
                        if board[i+innerrow][j+innercol] != ".":
                            squareset.add(board[i+innerrow][j+innercol])
                            squarecount += 1
                if squarecount != len(squareset):
                    return False

        return True