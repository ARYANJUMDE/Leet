# Last updated: 12/19/2026, 2:48:24 PM
1class Solution:
2    def isPrefixString(self, s: str, words: list[str]) -> bool:
3        # if len(s)<len(words[0]):
4        #     return False
5        # t=''.join(words)
6        # if s==t[:len(s)]:
7        #     return True
8        # return False
9        t=""
10        for i in range(len(words)):
11            t=t+words[i]
12            if t==s:
13                return True
14        return False