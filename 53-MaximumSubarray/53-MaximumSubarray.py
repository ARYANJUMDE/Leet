# Last updated: 12/28/2026, 6:08:13 PM
1class Solution:
2    def maxSubArray(self, nums: list[int]) -> int:
3        max_sum=float('-inf')
4        curr_sum=0
5        left=0
6        right=0
7        while right<len(nums):
8            curr_sum=curr_sum+nums[right]
9            if curr_sum<0:
10                while curr_sum<0:
11                    curr_sum=curr_sum-nums[left]
12                    left=left+1
13            if curr_sum>max_sum:
14                max_sum=curr_sum
15            right=right+1
16        if max_sum==0 and 0 not in nums:
17            return max(nums)
18        return max_sum