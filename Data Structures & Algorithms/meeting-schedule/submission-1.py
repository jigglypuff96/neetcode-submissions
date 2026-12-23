"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals.sort(key=lambda x: x.start) #这个要记住！
        if not intervals:
            return True
        end = intervals[0].end
        for interval in intervals[1:]:
            start = interval.start
            if start < end:
                return False
            end = interval.end
        return True