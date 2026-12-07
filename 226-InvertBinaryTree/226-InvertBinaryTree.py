# Last updated: 12/7/2026, 12:51:16 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def invertTree(self, root: TreeNode | None) -> TreeNode | None:
9        if root==None:
10            return None
11        from collections import deque
12        queue=deque([])
13        queue.append(root)
14        while len(queue)>0:
15            i=len(queue)
16            while i>0:
17                t=queue.popleft()
18                t.left,t.right=t.right,t.left
19                if t.left!=None:
20                    queue.append(t.left)
21                if t.right!=None:
22                    queue.append(t.right)
23                i=i-1
24        return root
25        
26        