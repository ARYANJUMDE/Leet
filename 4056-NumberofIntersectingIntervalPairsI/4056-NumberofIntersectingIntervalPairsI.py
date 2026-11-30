# Last updated: 11/30/2026, 10:35:26 AM
1class Solution:
2    def countIntersectingIntervals(self, intervals: list[list[int]]) -> int:
3        intervals=sorted(intervals,key=lambda x:x[0])
4        count=0
5        for i in range(len(intervals)):
6            for j in range(i+1,len(intervals)):
7                if intervals[i][1]>=intervals[j][0]:
8                    count=count+1
9                else:
10                    break
11        return count
12
13        