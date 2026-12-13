# Last updated: 12/13/2026, 10:53:55 AM
1class Solution:
2    def replaceDigits(self, s: str) -> str:
3        st=""
4        for i in range(len(s)):
5            if i%2==0:
6                st=st+s[i]
7            else:
8                p=ord(st[-1])
9                z=p+int(s[i])
10                st=st+chr(z)
11        return st
12
13
14        