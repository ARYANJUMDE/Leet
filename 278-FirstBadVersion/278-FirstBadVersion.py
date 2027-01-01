# Last updated: 1/1/2027, 12:12:16 PM
1# The isBadVersion API is already defined for you.
2# def isBadVersion(version: int) -> bool:
3
4class Solution:
5    def firstBadVersion(self, n: int) -> int:
6        maxi=n
7        mini=0
8        while maxi>=mini:
9            mid=(maxi+mini)//2
10            t=isBadVersion(mid)
11            if t==False:
12                mini=mid+1
13            else:
14                maxi=mid-1
15        return mini
16                    
17
18            
19        
20        