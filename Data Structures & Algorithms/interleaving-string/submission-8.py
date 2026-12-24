class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        n1, n2, n3 = len(s1), len(s2), len(s3)
        dp = {}
        def helper(i1,i2,i3):
            # print ("i1,i 2,i3 = ", i1,i2,i3)
            if (i1,i2,i3) in dp:
                return dp[(i1,i2,i3)]
            
            if i1 >= n1 and i2 >= n2 and i3>=n3:
                return True
            if i3 >= n3:
                return i1 >= n1 and i2 >= n2
            if i1 >= n1:
                return s2[i2:] == s3[i3:]
            if i2>=n2:
                return s1[i1:] == s3[i3:]
            res = False
            if s1[i1] != s3[i3] and s2[i2] == s3[i3]:
                res = res or helper(i1+1,i2+1,i3)
            if s1[i1] == s3[i3]:
                res = res or helper(i1+1,i2,i3+1) 
            if s2[i2] == s3[i3]:
                res = res or helper(i1,i2+1,i3+1)
            
            
            dp[(i1,i2,i3)] = res
            # print("dp[(i1,i2,i3)] = ", dp[(i1,i2,i3)])
            return dp[(i1,i2,i3)]
        return helper(0,0,0)