class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        visited = set()
        heap = [(0,0)]
        res = 0
        while len(visited) < len(points):
            score,nodeIndex = heapq.heappop(heap)
            if nodeIndex in visited:
                continue
            visited.add(nodeIndex)
            res += score
            for i in range(len(points)):
                if i not in visited:
                    heapq.heappush(heap, (abs(points[i][0] - points[nodeIndex][0])+ abs(points[i][1] - points[nodeIndex][1]),i))
        return res

        #这题还可以用union find 做
        #记得尝试一下
        #现在这个方法叫prim
        
