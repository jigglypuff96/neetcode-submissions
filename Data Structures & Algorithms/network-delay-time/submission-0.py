class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # dijkstra
        graph = defaultdict(list)
        for u,v,t in times:
            graph[u].append((v,t))
        heap = [(0,k)]
        dist = {}
        while heap:
            time, node = heapq.heappop(heap)
            if node in dist:
                continue
            dist[node] = time # 因为已经sort过
            for nei, cost in graph[node]:
                if nei not in dist:
                    heapq.heappush(heap, (time+cost, nei)) #注意是累积的time
        if len(dist) != n:
            return -1
        return max(dist.values())

        