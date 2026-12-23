class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        res = []
        n = len(intervals)
        i = 0

        while i < n:
            newInterval = intervals[i].copy()

            while i < n - 1 and newInterval[1] >= intervals[i + 1][0]:
                newInterval[1] = max(newInterval[1], intervals[i + 1][1])
                i += 1

            res.append(newInterval)
            i += 1

        return res