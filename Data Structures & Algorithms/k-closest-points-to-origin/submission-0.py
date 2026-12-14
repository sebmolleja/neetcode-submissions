class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        result = []
        origin = [0, 0]
        min_heap = []

        for i, point in enumerate(points):
            min_heap.append((math.dist(point, origin), i))
        
        heapq.heapify(min_heap)
        while k > 0:
            k_distance = heapq.heappop(min_heap)
            result.append(points[k_distance[1]])
            k -= 1
        
        return result
        

    """
    e_distance = sqrt((x1 - x2)^2 + (y1 - y2)^2))

    compare each point in points[i] to (0, 0)
    return k closest points
    min heap of points? at each point[i] we have a "node"
        - smallest is dicated by the distance calc though so the min heap needs to be created
          from the values of the distance
        - maybe map each points[i] to its distance

    algo:
    - iterate thorugh each points[i]
    - calculate the distance for the current i against (0, 0)
    - store in d_map the distance : i
    - min_heap on a list of d_map.keys()
    - pop while len(min_heap) > k to get min heap of size k
    - iterate thorugh the min_heap
    - at each distance get index and lookup in points[index] and append that val to result





    """
        