class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        adj = defaultdict(set)
        indegree = {c: 0 for word in words for c in word}
        totalNumLetter = len(indegree)
        # 两个一起比，且只用比相邻的两个，不用担心，隔着的 无法传递 大小信息，我们有adjacency list和indegree
        for i in range(len(words)-1):
            len1,len2 = len(words[i]), len(words[i+1])
            if len1 > len2 and words[i][:len2] == words[i+1][:len2]:
                return ""
            checkingIndex = 0
            minLen = min(len1,len2)
            while checkingIndex < minLen and words[i][checkingIndex] == words[i+1][checkingIndex]: #得要先查index 边界，不然会error
                checkingIndex += 1
            if checkingIndex < minLen:
                # 得要 查index有没有超出边界啊，不然要完啊
                if words[i+1][checkingIndex] not in adj[words[i][checkingIndex]]:
                    # 一定要查重这一步，不然indegree 可能一直重复叠加，毕竟同一对 char可能会出现多次，在多个word的不同地方
                    adj[words[i][checkingIndex]].add(words[i+1][checkingIndex])
                    indegree[words[i+1][checkingIndex]] += 1
        q = deque()
        for key in indegree:
            if indegree[key] == 0:
                q.append(key)
        res = ""
        while q:
            letter = q.popleft()
            res += letter
            for nxt in adj[letter]:
                indegree[nxt] -= 1
                if indegree[nxt] == 0:
                    q.append(nxt)
        if len(res) != totalNumLetter:
            print ("res = ", res)
            return ""
        return res

        
        
