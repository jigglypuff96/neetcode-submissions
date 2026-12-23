class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # 暴力dfs
        adj = defaultdict(list)
        for u,v,w in times:
            adj[u].append((v,w))

        dist = {node: float("inf") for node in range(1, n+1) } #先假设 都到不了 所以都是infinity
        def dfs(node, time):
            if time >= dist[node]:
                return
            #只要比当前时间短 都可以继续
            dist[node] = time # 比当前时间短 就更新时间
            for nei, w in adj[node]:
                dfs(nei, time+w)
        dfs(k,0)
        res = max(dist.values())
        if res < float("inf"):
            return res
        else:
            return -1