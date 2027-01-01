# Last updated: 1/1/2027, 8:56:41 PM
1class Solution:
2    def largestNumber(self, nums: list[int]) -> str:
3        x=[]
4        for i in range(len(nums)):
5            x.append(str(nums[i]))
6        x=sorted(x,key=lambda a:a*10,reverse=True)
7        if x[0]=="0":
8            return "0"
9        return ''.join(x)