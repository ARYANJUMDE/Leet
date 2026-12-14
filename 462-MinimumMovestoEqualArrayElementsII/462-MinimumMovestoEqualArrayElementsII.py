# Last updated: 12/14/2026, 11:26:45 AM
1class Solution:
2    def minMoves2(self, nums: list[int]) -> int:
3        nums.sort()
4        if len(nums)%2!=0:
5            x=len(nums)//2
6            z=nums[x]
7            count=0
8            for i in range(len(nums)):
9                count=count+abs(nums[i]-z)
10            return count
11        else:
12            o=(len(nums)//2)-1
13            c=nums[o]
14            count=0
15            for i in range(len(nums)):
16                count=count+abs(nums[i]-c)
17            return count
18
19
20        