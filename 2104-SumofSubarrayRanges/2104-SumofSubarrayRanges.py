# Last updated: 12/20/2026, 11:50:58 AM
1class Solution:
2    def subArrayRanges(self, nums: list[int]) -> int:
3        x=[]
4        for i in range(len(nums)):
5            t=[]
6            for j in range(i,len(nums)):
7                t.append(nums[j])
8                t.sort()
9                x.append(t[-1]-t[0])
10        return sum(x)
11        