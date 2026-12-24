class Twitter:

    def __init__(self):
        self.c = 0
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append([self.c, tweetId])
        self.c -= 1

    def getNewsFeed(self, userId: int) -> List[int]:
        res = []
        minHeap = []

        self.following[userId].add(userId)
        for followeeId in self.following[userId]:
            if not self.tweets[followeeId]:
                continue
            index = len(self.tweets[followeeId]) - 1
            c, tweetId = self.tweets[followeeId][index]
            heapq.heappush(minHeap, [c, tweetId, followeeId, index - 1])
        
        while len(res) < 10 and minHeap:
            c, tweetId, followeeId, index = heapq.heappop(minHeap)
            res.append(tweetId)
            
            if index >= 0:
                c, tweetId = self.tweets[followeeId][index]
                heapq.heappush(minHeap, [c, tweetId, followeeId, index - 1])

        return res

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followeeId in self.following[followerId]:
            self.following[followerId].remove(followeeId)
