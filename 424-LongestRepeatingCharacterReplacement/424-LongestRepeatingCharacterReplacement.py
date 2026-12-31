# Last updated: 12/31/2026, 5:07:30 PM
1class Solution:
2    def characterReplacement(self, s: str, k: int) -> int:
3        t=set()
4        for ch in s:
5            if ch not in t:
6                t.add(ch)
7        z=list(t)
8        max_len=float('-inf')
9        for i in range(len(z)):
10            right=0
11            left=0
12            count=0
13            p=k
14            while right<len(s):
15                if s[right]==z[i]:
16                    count=count+1
17                if s[right]!=z[i] and p>0:
18                    count=count+1
19                    p=p-1
20                elif s[right]!=z[i] and p==0:
21                    while p==0:
22                        if s[left]!=z[i]:
23                            p=p+1
24                        count=count-1
25                        left=left+1
26                    count=count+1
27                    p=p-1
28                if count>max_len:
29                    max_len=count
30                right=right+1
31        return max_len
32                    
33
34
35        
36        