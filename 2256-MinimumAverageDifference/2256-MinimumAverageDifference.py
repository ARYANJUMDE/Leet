# Last updated: 12/8/2026, 12:09:32 PM
1class Solution:
2    def minimumAverageDifference(self, nums: list[int]) -> int:
3        if len(nums)==1:
4            return 0
5        sum1=sum(nums)
6        sum2=0
7        count1=0
8        count2=len(nums)
9        min_diff=float('inf')
10        min_index=float('-inf')
11        for i in range(len(nums)):
12            sum1=sum1-nums[i]
13            sum2=sum2+nums[i]
14            count1=count1+1
15            count2=count2-1
16            div1=sum2//count1
17            if count2>0:
18                div2=sum1//count2
19            else:
20                div2=0
21            if abs(div1-div2)<min_diff:
22                min_diff=abs(div1-div2)
23                min_index=i
24        return min_index
25
26
27        