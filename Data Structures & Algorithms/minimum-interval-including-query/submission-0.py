class Solution:
    def minInterval(self, intervals: List[List[int]], queries: List[int]) -> List[int]:
        cache = {}
        for interval in intervals:
            left,right = interval
            size = right - left + 1
            for i in range(left,right+1):
                if i in cache:
                    cache[i] = min(cache[i], size)
                else:
                    cache[i] = size
        res = []
        for q in queries:
            if q in cache:
                res.append(cache[q])
            else:
                res.append(-1)
        return res
