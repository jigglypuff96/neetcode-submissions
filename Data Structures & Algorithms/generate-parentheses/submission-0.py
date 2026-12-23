class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        '''
        Valid rule: 
        1. # of left < n: we can add more left
        2. # of right < # of left: then we can add more right
        '''
        res = []

        def dfs(numLeft, numRight, currString):
            if len(currString) == 2*n:
                res.append(currString)
                return
            if numLeft < n:
                dfs(numLeft + 1, numRight, currString+'(')
            if numRight < numLeft:
                dfs(numLeft, numRight + 1, currString+')')
        dfs(0,0,'')
        return res