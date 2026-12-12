class Solution:
    def findMinHeightTrees(self, n: int, edges: List[List[int]]) -> List[int]:
        if n == 0:
            return []
        if n == 1:
            return [0]

        adj = [[] for _ in range(n)]
        for a, b in edges:
            adj[a].append(b)
            adj[b].append(a)

        def getHeight(root) -> int:
            height = -1
            queue = deque([root])
            visited = {root}

            while queue:
                for _ in range(len(queue)):
                    cur = queue.popleft()
                    for nei in adj[cur]:
                        if nei not in visited:
                            queue.append(nei)
                            visited.add(nei)
                height += 1
            return height

        def dfs(node, parent) -> int:
            height = 0
            for nei in adj[node]:
                if nei == parent:
                    continue
                height = max(height, 1 + dfs(nei, node))

            return height

        MTH = n
        result = []
        for i in range(n):
            height = dfs(i, -1)
            if height < MTH:
                MTH = height
                result = [i]
            elif height == MTH:
                result.append(i)

        return result

        

        