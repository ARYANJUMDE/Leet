# Last updated: 12/18/2026, 9:07:45 PM
1class Solution:
2    def fillCups(self, amount: list[int]) -> int:
3        count=0
4        amount.sort(reverse=True)
5        while len(amount)>0:
6            if amount[0]!=0:
7                amount[0]=amount[0]-1
8                count=count+1
9            if len(amount)>1:
10                if amount[1]!=0:
11                    amount[1]=amount[1]-1
12            if len(amount)>0:
13                if amount[-1]==0:
14                    amount.pop()
15            amount.sort(reverse=True)
16        return count
17            
18
19
20
21        