# Last updated: 12/30/2026, 12:45:18 PM
1class Solution:
2    def kthDistinct(self, arr: list[str], k: int) -> str:
3        t=dict()
4        for i in range(len(arr)):
5            if arr[i] not in t:
6                t[arr[i]]=1
7            else:
8                t[arr[i]]=t[arr[i]]+1
9        if len(t)>0:
10            t=sorted(t.items(),key=lambda t:t[1])
11        for i in range(len(t)):
12            if t[i][1]==1:
13                k=k-1
14            if k==0:
15                return t[i][0]
16            if t[i][1]>1 and k!=0:
17                return ""