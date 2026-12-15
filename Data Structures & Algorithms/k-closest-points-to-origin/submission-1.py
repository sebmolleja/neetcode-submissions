class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        result = []
        origin = [0, 0]
        min_heap = []

        for i, point in enumerate(points):
            distance = math.dist(point, origin)
            min_heap.append((distance, i))
        
        heapq.heapify(min_heap)

        while k > 0:
            k_distance = heapq.heappop(min_heap)
            result.append(points[k_distance[1]])
            k -= 1
        
        return result

                

        