class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        cacheLastIndex = {}
        for i in range(len(s)):
            cacheLastIndex[s[i]] = i
        res = []
        cnt = 0
        maxi = 0
        for index in range(len(s)):
            cnt += 1
            maxi = max(cacheLastIndex[s[index]],maxi)
            if maxi == index:
                res.append(cnt)
                maxi = 0
                cnt = 0
        return res