class Twitter:

    def __init__(self):
        self.timestamp = 0
        self.followMap = defaultdict(set)
        self.tweetMap = defaultdict(list)
        # tweetMap[userId] = [(timestamp, tweetId), ...]

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.timestamp += 1
        self.tweetMap[userId].append((self.timestamp, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        maxHeap = []

        users = set(self.followMap[userId])
        users.add(userId)

        for uid in users:
            tweets = self.tweetMap[uid]
            if tweets:
                idx = len(tweets) - 1
                timestamp, tweetId = tweets[idx]
                heapq.heappush(maxHeap, (-timestamp, tweetId, uid, idx))

        while maxHeap and len(res) < 10:
            negTime, tweetId, uid, idx = heapq.heappop(maxHeap)
            res.append(tweetId)

            if idx > 0:
                prevTime, prevTweetId = self.tweetMap[uid][idx - 1]
                heapq.heappush(maxHeap, (-prevTime, prevTweetId, uid, idx - 1))

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId != followeeId:
            self.followMap[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followMap[followerId].discard(followeeId)
