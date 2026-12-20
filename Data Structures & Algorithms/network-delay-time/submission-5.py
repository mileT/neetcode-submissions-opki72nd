class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n + 1)]
        for u, v, t in times:
            adj[u].append((v, t))

        distance = [float("inf")] * (n + 1)
        # distance[k] = 0

        # pq = [(0, k)]

        # while pq:
        #     time, node = heapq.heappop(pq)
        #     for nei, weight in adj[node]:
        #         if time + weight < distance[nei]:
        #             distance[nei] = time + weight
        #             heapq.heappush(pq, (distance[nei], nei))

        # time = max(distance[1:])

        def dfs(node, time):
            if time >= distance[node]:
                return
            distance[node] = time
            for nei, weight in adj[node]:
                dfs(nei, time + weight)
        
        dfs(k, 0)
        time = max(distance[1:])
        return time if time < float("inf") else -1
        