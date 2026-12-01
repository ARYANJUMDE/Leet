# Last updated: 12/1/2026, 5:17:17 PM
1class Solution:
2    def maxWidthOfVerticalArea(self, points: list[list[int]]) -> int:
3        points=sorted(points,key=lambda x:x[0])
4        diff=0
5        for i in range(len(points)-1):
6            t=points[i+1][0]-points[i][0]
7            if t>diff:
8                diff=t
9        return diff
10
11        