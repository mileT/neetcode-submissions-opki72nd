class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        n = numCourses
        adj = [[] for _ in range(n)]
        indegrees = [0] * n

        for a, b in prerequisites:
            adj[b].append(a)
            indegrees[a] += 1

        queue = deque()
        for i in range(n):
            if indegrees[i] == 0:
                queue.append(i)

        finished = 0
        while queue:
            cur = queue.popleft()
            finished += 1
            for nei in adj[cur]:
                indegrees[nei] -= 1
                if indegrees[nei] == 0:
                    queue.append(nei)

        return finished == n
        