class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        inDegree = [0] * numCourses
        adj = [[] for _ in range(numCourses)]
        for src, dst in prerequisites:
            inDegree[dst] += 1
            adj[src].append(dst)

        q = deque()
        for i in range(numCourses):
            if inDegree[i] == 0:
                q.append(i)

        finish = 0
        while q:
            course = q.popleft()
            finish += 1
            for nei in adj[course]:
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    q.append(nei)

        return finish == numCourses
        