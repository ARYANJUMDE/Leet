# Last updated: 12/11/2026, 5:51:39 PM
1class Solution:
2    def findAnagrams(self, s: str, p: str) -> list[int]:
3        t=sorted(p)
4        o=len(p)
5        x=[]
6        st=""
7        for i in range(len(s)):
8            st=st+s[i]
9            if len(st)==o:
10                if sorted(st)==t:
11                    x.append(i+1-o)
12                st=st[1:]
13        return x
14
15
16        