class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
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
                remaining, cooldown = next_exec.popleft()
                heapq.heappush(max_heap, -remaining)
            
            if max_heap:
                curr_task = -heapq.heappop(max_heap)
                curr_task -= 1
                if curr_task > 0:
                    next_exec.append((curr_task, cycle_count + n + 1))
        
        return cycle_count
        


        