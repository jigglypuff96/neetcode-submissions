class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        len1, len2 = len(s), len(t)
        uniqueCharInT = set([char for char in t])
        uniqueCharFromTInS = defaultdict(int)
        # onlyCharAmount = {}

        # for inverseIndex in range(len1-1, -1,-1):
        #     currentChar = s[inverseIndex]
        #     if currentChar in uniqueCharInT:
        #         uniqueCharFromTInS[currentChar] += 1 
        #         if currentChar not in onlyCharAmount:
        #             onlyCharAmount[currentChar] = [-1 for _ in range(len1)]
        #         onlyCharAmount[currentChar][inverseIndex] = uniqueCharFromTInS[currentChar]
        # # print("uniqueCharFromTInS = ", uniqueCharFromTInS)
        # for char in onlyCharAmount:
        #     currentAmount = 0
        #     for inverseIndex in range(len1-1, -1,-1):
                
        #         if onlyCharAmount[char][inverseIndex] == -1:
        #             onlyCharAmount[char][inverseIndex] = currentAmount
        #         else:
        #             currentAmount = onlyCharAmount[char][inverseIndex]
        # for char in onlyCharAmount:
            # print (f"char = {char}, 出现的次数 = {onlyCharAmount[char]}")

        dp = {}
        def helper(index1,index2, prevMatch):
            if index2 >= len2:
                return 1
            if index1 >= len1:
                return 0
            if (index1,index2, prevMatch) in dp:
                return dp[(index1,index2, prevMatch)]
            res = 0
            res += helper(index1+1,index2, prevMatch)
            if s[index1] == t[index2]:
                
                # if prevMatch == "":
                #     prevMatchCutAmount = 0
                # else:
                #     prevMatchCutAmount = onlyCharAmount[prevMatch][index1]
                # res += (prevMatchInitialAmount - prevMatchCutAmount)*helper(index1+1,index2+1,onlyCharAmount[s[index1]][index1],s[index1])
                res += helper(index1+1,index2+1,s[index1])
            dp[(index1,index2, prevMatch)] = res
            return res
        return helper(0,0,"")
            



            
            