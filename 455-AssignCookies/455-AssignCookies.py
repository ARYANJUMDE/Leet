# Last updated: 1/1/2027, 12:35:46 PM
1class Solution:
2    def findContentChildren(self, g: list[int], s: list[int]) -> int:
3        g.sort()
4        s.sort()
5        count=0
6        left=0
7        for i in range(len(s)):
8            if left<len(g):
9                if s[i]>=g[left]:
10                    count=count+1
11                    left=left+1
12        return count
13        