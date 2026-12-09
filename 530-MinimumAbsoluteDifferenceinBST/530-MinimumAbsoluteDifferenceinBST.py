# Last updated: 12/9/2026, 10:59:55 AM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def getMinimumDifference(self, root: Optional[TreeNode]) -> int:
9        from collections import deque
10        queue=deque([])
11        queue.append(root)
12        result=[]
13        while len(queue)>0:
14            t=queue.popleft()
15            result.append(t.val)
16            if t.left!=None:
17                queue.append(t.left)
18            if t.right!=None:
19                queue.append(t.right)
20        result=sorted(result)
21        min_res=float('inf')
22        for i in range(len(result)-1):
23            u=abs(result[i]-result[i+1])
24            if u<min_res:
25                min_res=u
26        return min_res
27        