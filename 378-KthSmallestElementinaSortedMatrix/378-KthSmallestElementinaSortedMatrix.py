# Last updated: 12/5/2026, 6:00:06 PM
1class Solution:
2    def kthSmallest(self, matrix: list[list[int]], k: int) -> int:
3        x=[]
4        for i in range(len(matrix)):
5            for j in range(len(matrix[0])):
6                x.append(matrix[i][j])
7        x=sorted(x)
8        return x[k-1]