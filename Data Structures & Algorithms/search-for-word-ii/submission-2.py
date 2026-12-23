class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = None
class Solution:
    
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        rows, cols = len(board), len(board[0])
        res = []
        root = TrieNode()
        for word in words:
            cur = root
            for c in word:
                if c not in cur.children:
                    cur.children[c] = TrieNode()
                cur = cur.children[c]
            cur.word = word
        def dfs(i, j, node):
            """
            这里采用的是“标准写法”：
            👉 当前层：先吃 board[i][j]，再检查 nxt.word

            ----------------------------------------
            【核心状态定义】
            dfs(i, j, node) 表示：
                当前 Trie 节点 node 对应的是：
                👉 走到 (i, j) 之前的路径（不包含 board[i][j]）

            所以：
                board[i][j] 这个字符还没被“吃进 Trie”

            ----------------------------------------
            【为什么必须在这一层处理当前字符？】

            因为 DFS 的语义是：
                👉 每进入一层，就处理当前格子

            所以我们要在这一层做三件事：
                1. 判断当前字符是否能在 Trie 里继续（剪枝）
                2. 把当前字符加入路径（node → nxt）
                3. 判断“新路径”是否形成单词（nxt.word）

            ----------------------------------------
            【关键逻辑顺序】

            c = board[i][j]

            ① 如果 c 不在 node.children：
                👉 当前路径不是任何单词的前缀 → 直接剪枝
                👉 return

            ② nxt = node.children[c]
                👉 走一步 Trie（把当前字符加入路径）

            ③ 检查 nxt.word
                👉 现在路径 = “之前路径 + 当前字符”
                👉 如果是完整单词，就在这里收集

            ⚠️ 注意：
                这里检查的是 nxt.word，而不是 node.word

            ----------------------------------------
            【为什么不能用 node.word？】

            因为 node 表示的是：
                👉 “当前字符之前的路径”

            举例：
                words = ["oat", "oath"]
                当前路径是 "oa"
                当前格子是 't'

            此时：
                node = "oa"
                nxt  = "oat"

            正确问题是：
                "oat" 是不是单词？ → 看 nxt.word

            如果你检查 node.word：
                你在问的是：
                "oa" 是不是单词 ❌

            👉 会错过答案

            ----------------------------------------
            【为什么不建议“下一层再检查”？】

            理论上可以写成：
                在 dfs(...) 下一层检查 node.word

            但会带来几个严重问题：

            1️⃣ 状态语义混乱
                - 有时 node 表示“已经包含当前字符”
                - 有时又表示“还没包含”
                👉 很容易写错（你之前就踩坑了）

            2️⃣ 极容易写出错误的 return
                例如：
                    if node.word:
                        return   # ❌

                会导致：
                    找到 "oat" 后直接停止
                    "oath" 永远找不到

            3️⃣ 不符合 DFS 的自然语义
                DFS 的本质是：
                    👉 “每走一步，就处理当前状态”

                标准写法正好符合：
                    走一步 → 立刻判断是否形成单词

                而“下一层检查”相当于：
                    走完一步 → 延迟到下一层再处理
                👉 思维不直观

            ----------------------------------------
            【总结一句话】

            👉 node = 过去（还没包含当前字符）
            👉 nxt  = 现在（已经包含当前字符）

            👉 单词是否完成，一定发生在“现在”（nxt），而不是过去（node）

            ----------------------------------------
            【最终模板】

            c = board[i][j]
            if c not in node.children:
                return

            nxt = node.children[c]

            if nxt.word:
                res.append(nxt.word)
                nxt.word = None   # 防止重复

            # 然后继续 DFS 扩展
            """

            # ===== 标准实现 =====
            if i < 0 or i >= rows or j < 0 or j >= cols:
                return
            if board[i][j] == '#':
                return

            c = board[i][j]
            if c not in node.children:
                return

            nxt = node.children[c]

            if nxt.word:
                res.append(nxt.word)
                nxt.word = None

            board[i][j] = '#'

            dfs(i + 1, j, nxt)
            dfs(i - 1, j, nxt)
            dfs(i, j + 1, nxt)
            dfs(i, j - 1, nxt)

            board[i][j] = c
        
        
        for i in range(rows):
            for j in range(cols):
                dfs(i,j, root)
                    

        return res