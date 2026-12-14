"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals = sorted(intervals, key = lambda meeting: meeting.start)

        prev_endtime = 0
        for interval in intervals:
            if interval.start < prev_endtime:
                return False
            prev_endtime = interval.end

        return True
