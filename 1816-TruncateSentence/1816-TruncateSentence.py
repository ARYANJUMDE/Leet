# Last updated: 12/23/2026, 6:17:49 PM
1class Solution:
2    def truncateSentence(self, s: str, k: int) -> str:
3        x=s.split()
4        t=""
5        for i in range(0,k):
6            t=t+" "+x[i]
7        return t.strip()
8        