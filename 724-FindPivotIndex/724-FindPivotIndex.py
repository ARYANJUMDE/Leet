# Last updated: 12/29/2026, 11:09:29 AM
1class Solution:
2    def pivotIndex(self, nums: list[int]) -> int:
3        t=sum(nums)
4        prefix=[0]
5        sum1=0
6        for i in range(1,len(nums)+1):
7            sum1=sum1+nums[i-1]
8            prefix.append(sum1)
9            z=t-sum1
10            if prefix[i-1]==z:
11                return i-1
12        return -1
13
14        # prefix=[nums[0]]
15        # for i in range(1,len(nums)):
16        #     prefix.append(nums[i]+prefix[-1])
17        # t=sum(nums)
18        # return prefix
19        #for i in range(len(prefix)):
20
21            
22
23
24
25
26        
27        