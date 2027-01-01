# Last updated: 1/1/2027, 5:31:24 PM
1class Solution:
2    def canCompleteCircuit(self, gas: list[int], cost: list[int]) -> int:
3        y=[]
4        for i in range(len(gas)):
5            y.append(gas[i]-cost[i])
6        if sum(y)<0:
7            return -1
8        sum1=0
9        index=0
10        for i in range(len(y)):
11            sum1=sum1+y[i]
12            if sum1<0:
13                index=i+1
14                sum1=0
15        return index
16
17
18        