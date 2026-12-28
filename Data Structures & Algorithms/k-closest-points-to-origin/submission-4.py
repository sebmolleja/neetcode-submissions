class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []
        origin = [0, 0]
        result = []

        for i, point in enumerate(points):
            min_heap.append((math.dist(point, origin), i))
        heapq.heapify(min_heap)

        while len(result) < k:
            k_distance, index = heapq.heappop(min_heap)
            result.append(points[index])
        
        return result

