class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""
        tcount = [0]*26*2
        for i in t:
            tcount[ord(i)- ord("a")] +=1
        scount = [0]*26*2
        for j in s:
            scount[ord(j)- ord("a")] +=1
        for k in range (52):
            if scount[k] - tcount[k] < 0:
                return ""
        l, r = 0, len(t)
        minlen = len(s)
        res = s
        while l <= len(s)-len(t):
            # print ("l = ", l, " s[l] = ", s[l])
            while r <= len(s):
                # print ("r = ", r, " s[r] = ", s[r-1])
                tempCount = [0]*26*2
                for m in s[l:r]:
                    tempCount[ord(m)- ord("a")] += 1
                # print ("tempCount = ", tempCount)
                match = 1
                for k in range (52):
                    if tempCount[k] - tcount[k] < 0:
                        match = 0
                        break
                if match and r-l < minlen:
                    minlen = r-l
                    res = s[l:r]
                    break
                r += 1
            l += 1
            r = l+len(t)
        return res