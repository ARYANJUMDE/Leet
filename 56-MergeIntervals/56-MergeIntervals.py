# Last updated: 1/1/2027, 6:53:20 PM
1class Solution:
2    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
3        intervals=sorted(intervals,key=lambda x:x[0])
4        t=len(intervals)
5        if t==1:
6            return intervals
7        x=[intervals[0]]
8        for i in range(2,len(intervals)+1):
9            if x[-1][1]>=intervals[i-1][0]:
10                x[-1]=[x[-1][0],max(x[-1][1],intervals[i-1][1])]
11            else:
12                x.append(intervals[i-1])
13        return x
14