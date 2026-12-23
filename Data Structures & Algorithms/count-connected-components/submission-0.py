class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # build adjacency graph
        adj = defaultdict(list)
        for pair in edges:
            u,v = pair
            adj[u].append(v)
            adj[v].append(u)
        visited = [0]*n
        def dfs(node):
            if visited[node]:
                return 
            visited[node] = 1
            for neighbor in adj[node]:
                dfs(neighbor)

        res = 0
        for i in range(n):
            if visited[i] == 0:
                dfs(i)
                res += 1
        return res


            