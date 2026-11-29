# Last updated: 11/29/2026, 10:47:02 AM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def deepestLeavesSum(self, root: TreeNode | None) -> int:
9        from collections import deque
10        queue=deque([])
11        queue.append(root)
12        result=[]
13        while len(queue)>0:
14            x=[]
15            t=len(queue)
16            while t>0:
17                o=queue.popleft()
18                x.append(o.val)
19                if o.left!=None:
20                    queue.append(o.left)
21                if o.right!=None:
22                    queue.append(o.right)
23                t=t-1
24            result.append(x)
25        return sum(result[-1])
26            
27        