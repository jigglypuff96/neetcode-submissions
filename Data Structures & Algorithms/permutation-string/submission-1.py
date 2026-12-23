class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1Count= [0] * 26
        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord('a')] += 1
        
        length = len(s1)
        if len(s2) < len(s1):
            return False
        l, r = 0, length
        while r <= len(s2):
            s2Count = [0] * 26
            for j in range (l,r):
                s2Count[ord(s2[j]) - ord('a')] += 1
            matches = 0
            for i in range(26):
                matches += (1 if s1Count[i] == s2Count[i] else 0)
            if matches == 26:
                return True
            l += 1
            r += 1
        return False
