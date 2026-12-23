class TrieNode:
    def __init__(self):
        self.children = {}
        self.word = False

class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
    def addWord(self, word: str) -> None:
        cur = self.root
        for c in word:
            if c not in cur.children:
                cur.children[c] = TrieNode()
            cur = cur.children[c]
        cur.word = True

    def search(self, word: str) -> bool:
        def dfs(cur, word):
            if not word:
                return cur.word   # 不能直接 return True，要看是不是完整单词

            if word[0] != '.':
                c = word[0]
                if c not in cur.children:
                    return False
                return dfs(cur.children[c], word[1:])

            else:
                for child in cur.children.values():   # 要遍历子节点，不是 key
                    if dfs(child, word[1:]):
                        return True
                return False

        cur = self.root
        return dfs(cur,word)
        