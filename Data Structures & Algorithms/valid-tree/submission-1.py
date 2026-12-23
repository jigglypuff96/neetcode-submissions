class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        '''
        A graph is a valid tree if:
        1. It has NO cycle
        2. it is fully connected = it has exactly n-1 edges
        3. 如果图是连通的，从任何一个点出发都能遍历整个图！
        '''
        if len(edges) != n-1:
            return False
        # build adjacency list
        adj = defaultdict(list)
        for pair in edges:
            u,v = pair
            adj[u].append(v)
            adj[v].append(u)
        visited = set()
        def dfs(node):
            if node in visited:
                return
            visited.add(node) #这个一定得在这儿， 因为代表当前visit了，不然永远0个东西visit了！！
            for neighbor in adj[node]:
                dfs(neighbor)
            # 不能在这里 visited.add(node)
        dfs(0)
        if len(visited) == n:
            return True
        return False

                

        

        