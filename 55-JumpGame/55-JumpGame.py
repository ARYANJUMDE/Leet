# Last updated: 1/1/2027, 4:22:51 PM
1class Solution:
2    def canJump(self, nums: list[int]) -> bool:
3        max_jump=0
4        for i in range(len(nums)):
5            if i>max_jump:
6                return False
7            curr_jump=i+nums[i]
8            if curr_jump>max_jump:
9                max_jump=curr_jump
10            if max_jump>=len(nums)-1:
11                return True
12        