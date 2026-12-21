# Last updated: 12/21/2026, 11:20:31 AM
1class Solution:
2    def findKthPositive(self, arr: list[int], k: int) -> int:
3        for i in range(1,99999):
4            if i not in arr:
5                k=k-1
6            if k==0:
7                return i
8            
9
10