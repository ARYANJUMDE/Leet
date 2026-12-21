# Last updated: 12/21/2026, 11:20:59 AM
1class Solution:
2    def findKthPositive(self, arr: list[int], k: int) -> int:
3        t=set(arr)
4        for i in range(1,99999):
5            if i not in t:
6                k=k-1
7            if k==0:
8                return i
9            
10
11