# Last updated: 12/12/2026, 11:54:28 AM
1class Solution:
2    def maxProduct(self, nums: List[int]) -> int:
3        x=[]
4        for i in range(len(nums)):
5            if nums[i]<0:
6                x.append([abs(nums[i]),-1])
7            else:
8                x.append([nums[i],1])
9        x=sorted(x,key=lambda x:x[0],reverse=True)
10        if (x[0][1]==-1 and x[1][1]==-1) or (x[0][1]==1 and x[1][1]==1):
11            return x[0][0]*x[1][0]*10**5
12        if (x[0][1]==-1 and x[1][1]==1) or (x[0][1]==1 and x[1][1]==-1):
13            return abs(x[0][0]*x[1][0]*(-10**5))
14        
15
16        