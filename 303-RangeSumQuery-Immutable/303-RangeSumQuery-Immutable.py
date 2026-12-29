# Last updated: 12/29/2026, 11:21:48 AM
1class NumArray:
2
3    def __init__(self, nums: list[int]):
4        self.prefix=[nums[0]]
5        for i in range(1,len(nums)):
6            self.prefix.append(nums[i]+self.prefix[-1])
7    def sumRange(self, left: int, right: int) -> int:
8        x=[]
9        if left==0:
10            x.append(self.prefix[right])
11        else:
12            for i in range(len(prefix)):
13                x.append(self.prefix[right]-self.prefix[left-1])
14        return x[0]
15
16
17# Your NumArray object will be instantiated and called as such:
18# obj = NumArray(nums)
19# param_1 = obj.sumRange(left,right)