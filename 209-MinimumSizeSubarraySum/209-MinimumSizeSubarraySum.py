# Last updated: 12/31/2026, 6:00:42 PM
1class Solution:
2    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
3        min_len=float('inf')
4        right=0
5        left=0
6        curr_sum=0
7        count=0
8        while right<len(nums):
9            curr_sum=curr_sum+nums[right]
10            count=count+1
11            if curr_sum==target:
12                if count<min_len:
13                    min_len=count
14            elif curr_sum>target:
15                if count<min_len:
16                    min_len=count
17                while curr_sum>target:
18                    curr_sum=curr_sum-nums[left]
19                    left=left+1
20                    count=count-1
21                    if curr_sum>=target:
22                        if count<min_len:
23                            min_len=count
24            right=right+1
25        if min_len!=float('inf'):
26            return min_len
27        return 0
28        
29            
30