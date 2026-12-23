class Twitter:

    def __init__(self):
        self.tweetList = []
        self.followDict = defaultdict(set)


    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweetList.append([userId, tweetId])

    def getNewsFeed(self, userId: int) -> List[int]:
        targetUserID = self.followDict[userId]
        fetchCnt = 0
        res = []
        tweetIndex = 0
        totalTweets = len(self.tweetList)
        while fetchCnt < 10 and tweetIndex< totalTweets:
            if self.tweetList[totalTweets - 1 - tweetIndex][0] in targetUserID or self.tweetList[totalTweets - 1 - tweetIndex][0] == userId:
                res.append(self.tweetList[totalTweets - 1 - tweetIndex][1])
                fetchCnt += 1
            tweetIndex += 1
        return res
    def follow(self, followerId: int, followeeId: int) -> None:
        self.followDict[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.followDict[followerId].discard(followeeId)
