class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        mydict = {}
        res = 0
        left = 0
        for i in range(len(s)):
            # print ("?before mydict = ", mydict)
            if s[i] in mydict:
                left = mydict[s[i]]+1
                for key in list(mydict.keys()):
                    if mydict[key] < mydict[s[i]]:
                        del mydict[key]
            mydict[s[i]] = i
            res = max(res,i-left+1)
            # print ("left = ", left)
            # print ("!after mydict = ", mydict)
            # print ("res = ", res)
        return res