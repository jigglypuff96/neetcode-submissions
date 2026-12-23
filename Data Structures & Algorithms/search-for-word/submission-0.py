class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def dfs(indexRow, indexCol, wordPart):
            if not wordPart:
                return True
            if indexRow >= numRow or indexRow < 0 or indexCol >= numCol or indexCol < 0:
                return False
            
            if wordPart[0] == board[indexRow][indexCol]:
                temp = board[indexRow][indexCol]
                board[indexRow][indexCol] = '.'
                res = dfs(indexRow + 1, indexCol, wordPart[1:]) or dfs(indexRow - 1, indexCol, wordPart[1:]) or dfs(indexRow, indexCol + 1, wordPart[1:]) or   dfs(indexRow, indexCol - 1, wordPart[1:])
                board[indexRow][indexCol] = temp
                return res
            else:
                return False
                

        if not word:
            return False
        numRow, numCol = len(board), len(board[0])

        for i in range(numRow):
            for j in range(numCol):
                if dfs(i,j, word):
                    return True
        return False
        
                
                    