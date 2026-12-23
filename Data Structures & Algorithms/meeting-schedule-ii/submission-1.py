"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:
        
        if not intervals:
            return 0
        intervals.sort(key= lambda x:x.start)

        rooms=[intervals[0].end]
        # heapq.heapify(rooms)
        for interval in intervals[1:]:
            isRoomAvailable = False
            for i in range(len(rooms)):
                room = rooms[i]
                if interval.start < room:
                    continue
                else:
                    isRoomAvailable = True
                    rooms[i] = interval.end
                    break
            if not isRoomAvailable:
                rooms.append(interval.end)
        return len(rooms)
