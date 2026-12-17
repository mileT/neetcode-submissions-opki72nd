class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:
        graph = defaultdict(list)
        n = len(equations)
        for i in range(len(equations)):
            a, b = equations[i]
            weight = values[i]
            graph[a].append((b, weight))
            graph[b].append((a, (1 / weight)))

        def bfs(a, b):
            if a not in graph or b not in graph:
                return -1.0
            elif a == b:
                return 1.0
            queue = deque([(a, 1.0)])
            visited = {a}
            while queue:
                node, product = queue.popleft()
                if node == b:
                    return product
                for nei, weight in graph[node]:
                    if nei not in visited:
                        visited.add(nei)
                        queue.append((nei, product * weight))
            return -1.0

        return [bfs(a, b) for a, b in queries]
