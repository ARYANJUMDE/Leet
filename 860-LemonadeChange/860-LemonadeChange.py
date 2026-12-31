# Last updated: 12/31/2026, 9:48:22 PM
1class Solution:
2    def lemonadeChange(self, bills: list[int]) -> bool:
3        x={5:0,10:0,20:0}
4        for i in range(len(bills)):
5            if bills[i]==5:
6                x[5]=x[5]+1
7            if bills[i]==10:
8                if x[5]!=0:
9                    x[5]=x[5]-1
10                    x[10]=x[10]+1
11                else:
12                    return False
13            if bills[i]==20:
14                if x[5]!=0 and x[10]!=0:
15                    x[5]=x[5]-1
16                    x[10]=x[10]-1
17                elif x[5]>=3:
18                    x[5]=x[5]-3
19                else:
20                    return False
21        return True