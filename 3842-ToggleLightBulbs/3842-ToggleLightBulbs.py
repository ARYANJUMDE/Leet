# Last updated: 12/26/2026, 11:09:01 AM
1class Solution:
2    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
3        t=[]
4        x=list(set(bulbs))
5        for i in range(len(x)):
6            if bulbs.count(x[i])%2!=0:
7                t.append(x[i])
8        t.sort()
9        return t
10
11        