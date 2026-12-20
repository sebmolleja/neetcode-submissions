class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        next_exec = collections.deque()
        task_freq = {}

        for task in tasks:
            task_freq[task] = task_freq.get(task, 0) + 1
        
        max_heap = [-freq for freq in task_freq.values()]
        heapq.heapify(max_heap)

        cycle_count = 0

        while max_heap or next_exec:
            cycle_count += 1

            if next_exec and next_exec[0][1] <= cycle_count:
                remaining, nxt = next_exec.popleft()
                heapq.heappush(max_heap, remaining)
            
            if max_heap:
                curr_task = -heapq.heappop(max_heap)
                curr_task -= 1
                if curr_task > 0:
                    next_exec.append((-curr_task, cycle_count + n + 1))
        
        return cycle_count



    """
    [A, A, A, A, B, B, C], n = 2

    [(4, 4), (2, 5), (1, 6)]
    (remaining, next_exec)

    - remaining is the count of freq left, substracts 1 each execution
    - next_exec is = curr_position + n + 1
    - next_exec only valid when remaining > 0

    algo:
    - freq map to count total freq of tasks[i], first value in my pair: map.values has the freq totals
    - second value in my pair is curr_position + n + 1
    - put pair in deque for sequence ordering, deque runs off exec pair [1] which is next_exec order
    - count is curr_position really


     """
