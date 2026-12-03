# Last updated: 12/3/2026, 12:57:24 PM
1# Definition for a binary tree node.
2# class TreeNode:
3#     def __init__(self, val=0, left=None, right=None):
4#         self.val = val
5#         self.left = left
6#         self.right = right
7class Solution:
8    def getAllElements(self, root1: TreeNode | None, root2: TreeNode | None) -> list[int]:
9        from collections import deque
10        if root1 is None and root2 is None:
11            return []
12        queue1=deque([])
13        queue2=deque([])
14        res1=[]
15        if root1 is None:
16            queue2.append(root2)
17            while len(queue2)>0:
18                p2=queue2.popleft()
19                res1.append(p2.val)
20                if p2.left!=None:
21                    queue2.append(p2.left)
22                if p2.right!=None:
23                    queue2.append(p2.right)
24            return sorted(res1)
25        if root2 is None:
26            queue1.append(root1)
27            while len(queue1)>0:
28                p1=queue1.popleft()
29                res1.append(p1.val)
30                if p1.left!=None:
31                    queue1.append(p1.left)
32                if p1.right!=None:
33                    queue1.append(p1.right)
34            return sorted(res1)
35        else:
36            queue1.append(root1)
37            queue2.append(root2)
38            while len(queue1)>0:
39                p1=queue1.popleft()
40                res1.append(p1.val)
41                if p1.left!=None:
42                    queue1.append(p1.left)
43                if p1.right!=None:
44                    queue1.append(p1.right)
45            while len(queue2)>0:
46                p2=queue2.popleft()
47                res1.append(p2.val)
48                if p2.left!=None:
49                    queue2.append(p2.left)
50                if p2.right!=None:
51                    queue2.append(p2.right)
52            return sorted(res1)
53
54
55        