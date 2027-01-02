# Last updated: 1/2/2027, 5:35:55 PM
1class Solution:
2    def findMaxLength(self, nums: List[int]) -> int:
3        prefix=[0]
4        for i in range(len(nums)):
5            if nums[i]==0:
6                prefix.append(prefix[-1]-1)
7            else:
8                prefix.append(prefix[-1]+1)
9        max_len=float('-inf')
10        d={0:0}
11        curr_len=0
12        for i in range(1,len(prefix)):
13            if prefix[i] not in d:
14                d[prefix[i]]=i
15            else:
16                curr_len=i-d[prefix[i]]
17                if curr_len>max_len:
18                    max_len=curr_len
19        if max_len==float('-inf'):
20            return 0
21        return max_len
22
23
24        
25        