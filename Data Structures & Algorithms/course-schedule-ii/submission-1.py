class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # 这道题其实和上一道题差距很大
        # 上一道找cycle 是用dfs
        # 这一道应该找bfs 来记录path
        # 然后应该找的是一个孩子有几个爹，找出一个课程的所有prereq，只有所有prereq上完了 才能上那个课
        # ！！！一个节点只有在“所有前置条件完成”之后，才能被处理。indegree == 0 这个判断是拓扑排序的核心，不是可选逻辑
        # 怎么解决cyclic： indegree 变 0 的前提是：有人先被处理
        #cycle 的问题是：没有“起点”（indegree=0），所以永远不会开始
        # 
        indegree = [0] * numCourses
        whatToTakeNextCache = defaultdict(list)
        for pair in prerequisites:
            course, pre = pair
            indegree[course] += 1
            whatToTakeNextCache[pre].append(course)
        q = deque()
        for i in range(numCourses):
            if indegree[i] == 0:
                q.append(i)
        res = []
        while q:
            noPrereqCourse = q.popleft()
            res.append(noPrereqCourse)
            for nextCourse in whatToTakeNextCache[noPrereqCourse]:
                indegree[nextCourse] -= 1
                if indegree[nextCourse] == 0:
                    q.append(nextCourse)
        if len(res) == numCourses:
            return res
        return []