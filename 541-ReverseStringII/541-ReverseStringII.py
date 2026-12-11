# Last updated: 12/11/2026, 12:29:09 PM
1class Solution:
2    def reverseStr(self, s: str, k: int) -> str:
3        if len(s)<=k:
4            return s[::-1]
5        else:
6            for i in range(0,len(s),2*k):
7                s=s[:i]+s[i:i+k][::-1]+s[i+k:]
8            return s
9
10        