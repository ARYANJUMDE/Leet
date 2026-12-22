# Last updated: 12/22/2026, 5:23:59 PM
1class Solution:
2    def minDeletion(self, s: str, k: int) -> int:
3        o=""
4        for i in range(len(s)):
5            if s[i] not in o:
6                o=o+s[i]
7        if len(o)<=k:
8            return 0
9        else:
10            t={}
11            for i in s:
12                if i not in t:
13                    t[i]=1
14                else:
15                    t[i]=t[i]+1
16            t=sorted(t.items(),key=lambda x:x[1])
17            count=0
18            z=len(t)
19            for i in range(len(t)):
20                count=count+t[i][1]
21                if z-i-1==k:
22                    return count
23            
24        # for i in range(len(s)):
25        #     if s[i] not in t:
26        #         t=t+s[i]
27        # if len(t)>k:
28
29        