class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        '''遇到重叠时，删掉“结束更晚”的那个。'''
        intervals.sort()

        remove = 0
        prevEnd = intervals[0][1]

        for start, end in intervals[1:]:
            if start >= prevEnd:
                prevEnd = end
            else:
                remove += 1
                prevEnd = min(prevEnd, end)

        return remove