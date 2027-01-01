class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = defaultdict(list)
        for u, v, t in times:
            adj[u].append((v, t))
        minHeap = [(0, k)]
        visited = set()
        delay = 0

        while minHeap:
            time, node = heapq.heappop(minHeap)
            if node in visited:
                continue
            visited.add(node)
            delay = time
            for neighbor, weight in adj[node]:
                if neighbor not in visited:
                    heapq.heappush(minHeap, (delay + weight, neighbor))
        
        return delay if len(visited) == n else -1
        