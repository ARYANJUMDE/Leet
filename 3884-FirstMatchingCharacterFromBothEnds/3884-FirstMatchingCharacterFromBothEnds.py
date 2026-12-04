# Last updated: 12/4/2026, 6:50:19 PM
1class Solution:
2    def firstMatchingIndex(self, s: str) -> int:
3        for i in range(0,(len(s)//2)+1):
4            if s[i]==s[len(s)-i-1]:
5                return i
6        return -1
7
8