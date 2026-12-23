class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        numRow, numCol = len(grid), len(grid[0])
        heap = [(grid[0][0], 0,0)]
        directions = [(0,1), (1,0), (0,-1), (-1,0)]
        res = -float("Inf")
        visited = set()
        while True:
            time, r,c = heapq.heappop(heap)
            visited.add((r,c))
            for dx,dy in directions:
                nx, ny = r+dx, c+ dy
                if 0<=nx<numRow and 0<=ny<numCol and (nx,ny) not in visited:
                    
                    if nx == numRow-1 and ny == numCol-1:
                        return max(time,grid[nx][ny])
                    heapq.heappush(heap,(max(time,grid[nx][ny]),nx,ny))
                    visited.add((nx,ny))
                    
        
        
            

            
        '''
        你担心的是这样一种情况：

        现在算法选了一条路径，它的代价是 8
        但其实存在一条更好的路径，代价是 6
        只是这条更好的路径还没有被发现

        我们来假设这种情况真的存在

        假设有一条更优路径，从起点到终点，整条路径上的最大高度是 6

        那么这条路径上的每一个格子，它的高度都必须小于等于 6
        因为路径的代价就是路径上的最大值

        现在看算法是怎么扩展的

        从起点开始，算法会把所有邻居加入 heap
        如果某个邻居在那条“更优路径”上，那么它的高度一定小于等于 6
        所以它进入 heap 的时候，代价也是小于等于 6

        然后算法每次都会从 heap 里取出当前代价最小的那个

        所以：

        如果 heap 里有一些节点的代价是小于等于 6
        还有一些节点的代价是 8
        那么算法一定会先处理那些小于等于 6 的节点

        继续往前走：

        那条更优路径上的第二个点，也会被加入 heap，代价仍然小于等于 6
        第三个点也是
        一直到终点

        也就是说，这条更优路径会一步一步被推进
        而且每一步的代价都不超过 6

        因此，在任何一个时刻，只要这条路径还没走完
        heap 里就一定存在代价小于等于 6 的节点

        那么算法就不可能去选代价为 8 的节点
        因为 8 比 6 大

        所以就不可能发生：

        先选了 8
        后面才发现 6

        结论是：

        如果真的存在一条更优路径（比如 6）
        它一定会更早被算法一步一步走出来
        不可能被“藏在后面”

        所以算法不会因为“只选当前最小”而错过全局最优

        这就是为什么 Dijkstra 在这个问题里是正确的
        '''