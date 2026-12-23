class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # 检测环时，visited 应该表示“当前递归路径”，不是“所有访问过的节点”。
        courseCache = defaultdict(set)
        for pair in prerequisites:
            course, prereq = pair
            courseCache[course].add(prereq)
        print (courseCache)
        def dfs(courseIndex, visited):
            res = True
            for prereq in courseCache[courseIndex]:
                if prereq in visited:
                    return False
                visited.add(prereq)
                res = res and dfs(prereq,visited)
                visited.remove(prereq)
            return res
        
        for i in range(numCourses):
            visited = set()
            visited.add(i)
            if not dfs(i, visited):
                return False
        return True
