# Last updated: 12/31/2026, 4:36:35 PM
1class Solution:
2    def longestOnes(self, nums: list[int], k: int) -> int:
3        left=0
4        right=0
5        max_len=float('-inf')
6        count=0
7        while right<len(nums):
8            if nums[right]==1:
9                count=count+1
10            if nums[right]==0 and k>0:
11                count=count+1
12                k=k-1
13            elif nums[right]==0 and k==0:
14                while k==0:
15                    if nums[left]==0:
16                        k=k+1
17                    left=left+1
18                    count=count-1
19                count=count+1
20                k=k-1
21            if count>max_len:
22                max_len=count
23            right=right+1
24        return max_len
25
26
27        