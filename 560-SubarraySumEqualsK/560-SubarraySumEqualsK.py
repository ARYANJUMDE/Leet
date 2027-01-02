# Last updated: 1/2/2027, 1:00:46 PM
1class Solution:
2    def subarraySum(self, nums: List[int], k: int) -> int:
3        prefix=[0]
4        for i in range(len(nums)):
5            prefix.append(nums[i]+prefix[-1])
6        d={0:1}
7        count=0
8        for i in range(1,len(prefix)):
9            target=prefix[i]-k
10            if target in d:
11                count=count+d[target]
12            if prefix[i] not in d:
13                d[prefix[i]]=1
14            else:
15                d[prefix[i]]=d[prefix[i]]+1
16        return count 
17
18        # prefix=[]
19        # for i in range(len(nums)):
20        #     if len(prefix)==0:
21        #         prefix.append(nums[i])
22        #     else:
23        #         prefix.append(nums[i]+prefix[-1])
24        # # left=0
25        # right=0
26        # curr_sum=0
27        # count=0
28        # while right<len(prefix):
29        #     curr_sum=curr_sum+prefix[right]
30        #     if curr_sum==k:
31        #         count=count+1
32        #     if curr_sum>k:
33        #         while curr_sum>k:
34        #             curr_sum=curr_sum-prefix[left]
35        #             left=left+1
36        #             if curr_sum==k:
37        #                 count=count+1
38        #     right=right+1
39        # return count