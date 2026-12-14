# 给定一系列的会议时间间隔intervals，包括起始和结束时间[[s1,e1],[s2,e2],...] (si < ei)，找到所需的最小的会议室数量。

import heapq


def min_meeting_rooms(intervals) -> int:
    minRoom = 0
    if not intervals:
        return minRoom

  
    intervals.sort(key=lambda x: x[0])

    rooms = []

    heapq.heappush(rooms, intervals[0][1]) #e
    minRoom = 1
    for interval in intervals[1:]:
        if rooms[0] <= interval[0]:
            heapq.heappop(rooms)
        heapq.heappush(rooms, interval[1])
        minRoom = max(minRoom, len(rooms))

    return minRoom

# TC1
intervals = [(0,30),(5,10),(15,20)] # expected 2
print(min_meeting_rooms(intervals))

# TC2
intervals = [(2,7)]
print(min_meeting_rooms(intervals))

#TC3 
intervals = [[0, 5], [1, 5], [5, 10], [5, 12]]
print(min_meeting_rooms(intervals))