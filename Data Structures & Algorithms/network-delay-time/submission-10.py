class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]
        for u, v, t in times:
            adj[u].append((v, t))
        delays = [float('inf')] * (n + 1)
        delays[k] = 0

        # heap = deque([(k, 0)])
        heap = [(0, k)]

        while heap:
            # node, time = heappop(heap)
            time, node = heapq.heappop(heap)
            # if time > delays[node]:
            #     continue
            for nei, weight in adj[node]:
                if delays[nei] > time + weight:
                    delays[nei] = time + weight
                    heapq.heappush(heap,(time + weight, nei))


        
        # def dfs(node, time):
        #     if time >= delays[node]:
        #         return
        #     delays[node] = time
        #     for nei, weight in adj[node]:
        #         dfs(nei, time + weight)

        # dfs(k, 0)
        delay = max(delays[1:])
        return delay if delay < float('inf') else -1