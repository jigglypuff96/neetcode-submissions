class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        adj = defaultdict(list)
        for fromi, toi in tickets:
            heapq.heappush(adj[fromi],toi)
        path = []
        def dfs(city):
            while adj[city]:
                nextDest = heapq.heappop(adj[city])
                dfs(nextDest)
            path.append(city)
        dfs("JFK")
        return path[::-1]