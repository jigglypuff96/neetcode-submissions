class Solution:
    def partition(self, s: str) -> List[List[str]]:
        '''
        question: when to start a new list
        example: s = "aaaba"
        output? [["a","a","a","b","a"], ["aa","aba"], ["a","a","aba"], ["aa","aba"]]
        好像很难early stop/prune?
        '''
        res = []
        lens = len(s)
        cacheValid = {}
        def isValid(leftIdx, rightIdx):

            if (leftIdx, rightIdx) in cacheValid:
                return cacheValid[(leftIdx, rightIdx)]

            substring = s[leftIdx:rightIdx]
            left, right = 0, len(substring)-1
            while left < right:
                if substring[left] != substring[right]:
                    cacheValid[(leftIdx, rightIdx)] = False
                    return False
                left += 1
                right -= 1
            cacheValid[(leftIdx, rightIdx)] = True
            return True
    
        def dfs(start, currList):
            nonlocal res
            if start >= lens:
                # print("currList to append = ", currList)
                if currList != []:
                    res.append(currList[:])
                return

            for i in range(start+1, lens+1):
                # print ("start = ", start, ", i = ", i)
                if isValid(start, i):
                    # print ("is Valid")
                    currList.append(s[start:i])
                    # print("currList = ", currList)
                    dfs(i, currList)
                    currList.pop()
                    

        dfs(0, [])
        return res
                    


