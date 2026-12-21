class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        adj =  [[] for _ in range(n + 1)]
        for u, v, t in times:
            adj[u].append((v, t))
        delays = [float("inf")] * (n + 1)

        def dfs(node, time):
            if delays[node] <= time:
                return
            delays[node] = time
            for nei, weight in adj[node]:
                dfs(nei, time + weight)

        dfs(k, 0)
        result = max(delays[1:])
        return result if result < float("inf") else -1