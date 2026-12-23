"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        """
        ================================
        ❌ 你之前的思路（总结一下）
        ================================

        你做了两件事：

        1️⃣ 用 DFS 把图转成：
            val -> [neighbor vals] 的字典（cache）

        2️⃣ 再用另一个 DFS 根据这个字典 rebuild 图

        --------------------------------

        ❌ 这个思路的问题：

        【问题 1】你把“节点对象”降级成了“数字 val”
            👉 图本质是：Node 对象之间的引用关系
            👉 你变成了：int -> list[int]

            ❗丢失信息：
                - 原始节点 identity（对象本身）
                - 无法区分“不同节点但 val 相同”（虽然这题没坑你）

        --------------------------------

        【问题 2】第一遍 DFS 会死循环（图有环）

            你的代码：
                if neighbor.val not in cache[cur.val]:

            ❗这只是在“当前节点的邻居列表”里去重
            ❗但不能防止：
                1 -> 2 -> 1 -> 2 无限递归

            👉 正确需要的是：
                visited = set()（全局）

        --------------------------------

        【问题 3】第二遍 DFS 还是会死循环

            你 rebuild 图时：

                dfs2(1) → dfs2(2) → dfs2(1) → dfs2(2)...

            ❗因为你没有：
                “旧节点 → 新节点”的缓存

        --------------------------------

        【问题 4】你把问题“做复杂了”

        你在做：
            图 → adjacency list → 再变回图

        但这题真正想考的是：

            👉 一边遍历图，一边复制图（同步进行）

        =================================
        ✅ 正确思路（核心）
        =================================

        👉 用一个 hashmap：
            old_node → new_node

        👉 DFS 时：
            - 每遇到一个旧节点：
                如果已经复制过 → 直接返回
                如果没复制过 → 创建新节点，并记录映射

        👉 然后递归复制 neighbors

        =================================
        🔥 关键 insight（一定要记住）
        =================================

        这题不是在 copy “值”，而是在 copy：

            👉 “节点对象 + 指针结构”

        所以必须用：
            old_node（对象）作为 key

        而不是：
            node.val

        =================================
        """
        # 进dfs 的永远是 旧的， 出dfs永远是新的

        if not node:
            return None
        cache = {}
        def dfs(curr):
            if curr in cache:
                return cache[curr]
            copyOfCurr = Node(curr.val)
            cache[curr] = copyOfCurr
            neighbors = []
            for neighborNode in curr.neighbors:
                neighbors.append(dfs(neighborNode))
            copyOfCurr.neighbors = neighbors
            return copyOfCurr
        return dfs(node)
        
