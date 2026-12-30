class Twitter:

    def __init__(self):
        self.tweet_counter = 0
        self.tweets = defaultdict(list) # userId: (tweetCount, listIdx, userId, tweetId)[]
        self.following = defaultdict(set)
        

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweet_counter += 1
        self.tweets[userId].append((self.tweet_counter, len(self.tweets[userId]), userId, tweetId))
        

    def getNewsFeed(self, userId: int) -> List[int]:
        max_heap = []
        candidates = self.following[userId]
        candidates.add(userId)
        for followee in candidates:
            length = len(self.tweets[followee])
            if length > 0:
                heapq.heappush_max(max_heap, self.tweets[followee][length - 1])

        res = []
        while len(res) < 10 and max_heap:
            _, idx, tweeterId, tweetId = heapq.heappop_max(max_heap)
            res.append(tweetId)
            if idx > 0:
                heapq.heappush_max(max_heap, self.tweets[tweeterId][idx - 1])
        return res

        

    def follow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        self.following[followerId].add(followeeId)
        

    def unfollow(self, followerId: int, followeeId: int) -> None:
        if followerId == followeeId:
            return
        self.following[followerId].discard(followeeId)
        
