# Last updated: 1/1/2027, 3:55:58 PM
1class Solution:
2    def twoCitySchedCost(self, costs: list[list[int]]) -> int:
3        x=[]
4        for i in range(len(costs)):
5            x.append([costs[i][0],costs[i][1],costs[i][0]-costs[i][1]])
6        x=sorted(x,key=lambda x:x[2])
7        cost=0
8        for i in range(len(x)//2):
9            cost=cost+x[i][0]
10        for j in range(len(x)//2,len(x)):
11            cost=cost+x[j][1]
12        return cost
13