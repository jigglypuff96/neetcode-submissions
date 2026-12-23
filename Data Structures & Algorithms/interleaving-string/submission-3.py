class Solution:
    def isInterleave(self, s1: str, s2: str, s3: str) -> bool:
        def dfs(i,j,k,c1,c2,current):
            # print(i,j,k,c1,c2,current)
            if k == len(s3):
                if i < len(s1) or j < len(s2):
                    return False
                if abs(c1-c2) <= 1:
                    return True
                else:
                    return False
            if current == 1:
                if i < len(s1) and  s1[i] == s3[k]:
                    return dfs(i+1,j,k+1,c1,c2,1)
                if j < len(s2) and s2[j] == s3[k]:
                    return dfs(i,j+1,k+1,c1,c2,2)
            if current == 2:
                if j < len(s2) and s2[j] == s3[k]:
                    return dfs(i,j+1,k+1,c1,c2+1,2)
                if i < len(s1) and s1[i] == s3[k]:
                    return dfs(i+1,j,k+1,c1+1,c2,1)
            if current == 0:
                if i < len(s1) and s1[i] == s3[k] and j < len(s2) and s2[j] == s3[k]:
                    return dfs(i,j+1,k+1,c1,c2+1,2) or dfs(i+1,j,k+1,c1+1,c2,1)
                if i < len(s1) and s1[i] == s3[k]:
                    return dfs(i+1,j,k+1,c1+1,c2,1)
                if j < len(s2) and s2[j] == s3[k]:
                    return dfs(i,j+1,k+1,c1,c2+1,2)
            return False

        return dfs(0,0,0,0,0,0)


