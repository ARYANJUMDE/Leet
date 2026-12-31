# Last updated: 12/31/2026, 1:44:42 PM
1class Solution:
2    def findMaxAverage(self, nums: list[int], k: int) -> float:
3        left=0
4        right=0
5        sum1=0
6        max_avg=float('-inf')
7        while right<len(nums):
8            if right-left<k:
9                sum1=sum1+nums[right]
10            if right-left==k-1:
11                avg=sum1/k
12                if avg>max_avg:
13                    max_avg=avg
14                sum1=sum1-nums[left]
15                left=left+1
16            right=right+1
17        return max_avg
18                
19
20
21
22
23        