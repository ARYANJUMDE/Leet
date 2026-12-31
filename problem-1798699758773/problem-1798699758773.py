# Last updated: 12/31/2026, 12:19:18 PM
1class Solution:
2    def findCenter(self, edges: list[list[int]]) -> int:
3        t1=edges[0][0]
4        t2=edges[0][1]
5        for i in range(1,len(edges)):
6            if t1!=edges[i][0] and t1!=edges[i][1]:
7                return t2
8        return t1
9        