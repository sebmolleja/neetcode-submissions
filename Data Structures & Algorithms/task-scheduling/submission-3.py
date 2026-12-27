class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # freq tasks map
        # heap of freq, next_exec
        task_freq = {}
        next_exec = collections.deque()

        for task in tasks:
            task_freq[task] = task_freq.get(task, 0) + 1
        
        max_heap = [-freq for freq in task_freq.values()]
        heapq.heapify(max_heap)

        cycle_count = 0

        while max_heap or next_exec:
            cycle_count += 1

            if next_exec and next_exec[0][1] <= cycle_count:
                remaining, nxt_pos = next_exec.popleft()
                heapq.heappush(max_heap, -remaining)

            if max_heap:
                remaining = -heapq.heappop(max_heap)
                remaining -= 1

                if remaining > 0:
                    next_exec.append((remaining, cycle_count + n + 1))
        
        return cycle_count
        