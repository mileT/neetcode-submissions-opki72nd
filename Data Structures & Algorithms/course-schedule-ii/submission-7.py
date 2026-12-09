class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        result = []
        n = numCourses
        inDegree = [0] * n
        adj = [[] for _ in range(n)]

        for a, b in prerequisites:
            inDegree[a] += 1
            adj[b].append(a)

        queue = deque()
        for i in range(n):
            if inDegree[i] == 0:
                queue.append(i)

        while queue:
            node = queue.popleft()
            result.append(node)

            for nei in adj[node]:
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    queue.append(nei)
                
        return result if len(result) == n else []
        