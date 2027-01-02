# Last updated: 1/2/2027, 11:49:07 AM
1class Solution:
2    def secondHighest(self, s: str) -> int:
3        x=set()
4        s1=set()
5        for i in range(0,10):
6            s1.add(str(i))
7        for i in range(len(s)):
8            if s[i] in s1:
9                x.add(int(s[i]))
10        if len(x)==1 or len(x)==0:
11            return -1
12        else:
13            t=list(x)
14            t.sort()
15            return t[-2]
16        
17            