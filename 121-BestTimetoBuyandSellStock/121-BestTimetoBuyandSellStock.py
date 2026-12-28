# Last updated: 12/28/2026, 6:55:36 PM
1class Solution:
2    def maxProfit(self, prices: list[int]) -> int:
3        max_diff=float('-inf')
4        curr_diff=0
5        left=0
6        right=0
7        while right<len(prices):
8            if prices[left]>prices[right]:
9                left=right
10            else:
11                curr_diff=prices[right]-prices[left]
12                if curr_diff>max_diff:
13                    max_diff=curr_diff
14            right=right+1
15        return max_diff
16        
17
18        