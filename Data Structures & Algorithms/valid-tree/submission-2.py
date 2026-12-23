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
        # bfs试一次
        q = deque([0])
        while q:
            currNode = q.popleft()
            if currNode not in visited:
                visited.add(currNode)
                for neighbor in adj[currNode]:
                    q.append(neighbor)
        if len(visited) == n:
            return True
        return False
            

                

        

        