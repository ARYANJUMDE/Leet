# Last updated: 12/31/2026, 8:57:30 PM
1class Solution:
2    def numSubarrayProductLessThanK(self, nums: list[int], k: int) -> int:
3        if k<=1:
4            return 0
5        curr_prod=1
6        count=0
7        right=0
8        left=0
9        while right<len(nums):
10            curr_prod=curr_prod*nums[right]
11            while curr_prod>=k:
12                curr_prod=curr_prod//nums[left]
13                left=left+1
14            count=count+(right-left)+1
15            right=right+1
16        return count
17        