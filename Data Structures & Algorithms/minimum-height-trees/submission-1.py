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

        MTH = float('inf')
        result = []
        for i in range(n):
            height = getHeight(i)
            if height < MTH:
                MTH = height
                result = [i]
            elif height == MTH:
                result.append(i)

        return result

        

        