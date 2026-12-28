# Last updated: 12/28/2026, 6:31:40 PM
1class Solution:
2    def moveZeroes(self, nums: list[int]) -> None:
3        t=len(nums)
4        p=nums.count(0)
5        i=0
6        while p>0:
7            if nums[i]==0:
8                nums.pop(i)
9                nums.append(0)
10                p=p-1
11                i=i
12            else:
13                i=i+1
14
15            
16
17        