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
        intervals.sort(key=lambda x: x.start)
        ends = [intervals[0].end] # end
        for i in range(1,len(intervals)):
            s, e = intervals[i].start, intervals[i].end

            if ends[0] <= s:
                heapq.heappop(ends)
            heapq.heappush(ends,e)

        return len(ends)