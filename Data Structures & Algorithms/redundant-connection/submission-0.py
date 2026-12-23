class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        n = len(edges) + 1
        parent = [x for x in range(n)]

        def union(a,b):
            rootA = find(a)
            rootB = find(b)

            if rootA == rootB:
                return False
            parent[rootA] = rootB
            return True
        def find(node):
            while parent[node] != node:
                parent[node] = parent[parent[node]]
                node = parent[node]
            return node

        '''
        为什么直接返回第一条失败的边？

        因为题目原本是树，只多加了一条边。

        所以按顺序处理时，第一次发现两个点已经连通的边，就是造成环的那条边

        在这道题里“第一次让 union 失败的边” = “环中最后出现的那条边”
        '''
        for u,v in edges:
            if not union(u,v):
                return [u, v]
