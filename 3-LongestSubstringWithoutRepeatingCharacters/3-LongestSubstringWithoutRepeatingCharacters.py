# Last updated: 12/31/2026, 2:05:16 PM
1class Solution:
2    def lengthOfLongestSubstring(self, s: str) -> int:
3        if s=="":
4            return 0
5        t=set()
6        right=0
7        left=0
8        max_len=float('-inf')
9        while right<len(s):
10            if s[right] not in t:
11                t.add(s[right])
12                if len(t)>max_len:
13                    max_len=len(t)
14            else:
15                while s[right] in t:
16                    t.remove(s[left])
17                    left=left+1
18                t.add(s[right])
19            right=right+1
20        return max_len