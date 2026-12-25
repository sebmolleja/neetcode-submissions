class Twitter:

    def __init__(self):
        self.count = 0
        self.follow_map = defaultdict(set)
        self.time_map = defaultdict(list) 

    def postTweet(self, userId: int, tweetId: int) -> None:
        # create a timeMap = {userId : (count,tweetId)}
        self.count += 1
        self.time_map[userId].append((self.count, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        # max_heap of (count, tweetId, userId, index)
        max_heap = []
        users = self.follow_map[userId]
        users.add(userId)

        for user in users:
            user_tweets = self.time_map[user] # list of pairs per user

            if user_tweets:
                index = len(user_tweets) - 1
                count, tweetId = user_tweets[index]

                max_heap.append((count, tweetId, user, index))
        
        max_heap = [(-count, tweetId, userId, index) for count, tweetId, userId, index in max_heap]
        heapq.heapify(max_heap)

        result = []

        while max_heap and len(result) < 10:
            count, tweetId, user, index = heapq.heappop(max_heap)
            result.append(tweetId)

            index -= 1
            if index >= 0:
                count, tweetId = self.time_map[user][index]
                heapq.heappush(max_heap, (-count, tweetId, user, index))

        return result

    def follow(self, followerId: int, followeeId: int) -> None:
        self.follow_map[followerId].add(followerId)
        self.follow_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follow_map[followerId].discard(followeeId)

        
    

