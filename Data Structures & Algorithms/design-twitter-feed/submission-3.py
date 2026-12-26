class Twitter:

    def __init__(self):
        self.count = 0
        self.time_map = defaultdict(list)
        self.follower_map = defaultdict(set)

    def postTweet(self, userId: int, tweetId: int) -> None:
        # time_map = {userId : [(count, tweetId)]}
        self.count += 1
        self.time_map[userId].append((self.count, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        # max_heap = (count, userId, tweetId, index)
        max_heap = []
        users = self.follower_map[userId]
        users.add(userId)

        for user in users:
            user_tweets = self.time_map[user]
            
            if user_tweets:
                index = len(user_tweets) - 1
                count, tweetId = user_tweets[index]

                max_heap.append((count, user, tweetId, index))
        
        max_heap = [(-count, user, tweetId, index) for count, user, tweetId, index in max_heap]
        heapq.heapify(max_heap)

        result = []

        while max_heap and len(result) < 10:
            count, user, tweetId, index = heapq.heappop(max_heap)
            result.append(tweetId)
            index -= 1

            if index >= 0:
                count, tweetId = self.time_map[user][index]
                heapq.heappush(max_heap, (-count, user, tweetId, index))
        
        return result


    def follow(self, followerId: int, followeeId: int) -> None:
        self.follower_map[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.follower_map[followerId].discard(followeeId)
        
