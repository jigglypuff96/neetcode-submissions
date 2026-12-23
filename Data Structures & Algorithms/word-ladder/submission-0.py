class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        '''为什么是 BFS？

        因为题目问的是：

        minimum number

        只要是图里的最短路径，优先想到：
        '''
        if endWord not in wordList:
            return 0
        patternCache = defaultdict(set)
        for word in wordList:
            for i in range(len(word)):
                pattern = word[:i]+'*'+word[i+1:]
                patternCache[pattern].add(word)
        q = deque([beginWord])
        explored = set()
        explored.add(beginWord)
        notFound = True
        level = 1
        while q and notFound:
            for _ in range(len(q)):
                word = q.popleft()
                for i in range(len(word)):
                    pattern = word[:i]+'*'+word[i+1:]
                    for nxt in patternCache[pattern]:
                        if nxt not in explored:
                            q.append(nxt)
                            explored.add(nxt)
                            if nxt == endWord:
                                notFound = False
                        
            level += 1
        if notFound:
            return 0
        return level
                    
        
        