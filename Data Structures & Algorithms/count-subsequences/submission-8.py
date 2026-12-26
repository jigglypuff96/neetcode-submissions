class Solution:
    def numDistinct(self, s: str, t: str) -> int:
        # bottom up
        # s   cacaat
        # t   111111
        # a   332210
        # c   211000
        # at  332210
        # cat 522000
        uniqueCharInT = set([_ for _ in t])
        singleCharDP = {}
        singleCharCount = defaultdict(int)
        for inverseIndex in range(len(s)-1, -1, -1):
            char = s[inverseIndex]
            if char in uniqueCharInT:
                singleCharCount[char] += 1
                if char not in singleCharDP:
                    singleCharDP[char] = [-1 for _ in range(len(s))]
                singleCharDP[char][inverseIndex] = singleCharCount[char]
        for char in singleCharCount:
            currentCount = 0
            for inverseIndex in range(len(s)-1, -1, -1):
                if singleCharDP[char][inverseIndex] == -1:
                    singleCharDP[char][inverseIndex] = currentCount
                else:
                    currentCount = singleCharDP[char][inverseIndex]
        if not t:
            return 0
        if t[-1] not in singleCharDP:
            return 0

        # print ("singleCharDP = ", singleCharDP)

        prevDP = singleCharDP[t[-1]]
        prevDP.append(0)
        
        for inverseIndexOfT in range(len(t)-2, -1, -1):
            currentCount = 0
            currentMatchingChar = t[inverseIndexOfT]
            nextDP = [0] * (len(s) + 1)
            for inverseIndexOfS in range(len(s)-1, -1, -1):
                if s[inverseIndexOfS] == currentMatchingChar:
                    currentCount += prevDP[inverseIndexOfS+1]
                nextDP[inverseIndexOfS] = currentCount
            prevDP = nextDP
            if prevDP[0] == 0:
                return 0
        return prevDP[0]

        
