class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        adj = defaultdict(list)
        inDegree = [0] * numCourses

        for pre, course in prerequisites:
            adj[pre].append(course)
            inDegree[course] += 1

        queue = deque([i for i in range(numCourses) if inDegree[i] == 0])
        ancestors = [set() for _ in range(numCourses)]

        while queue:
            cur = queue.popleft()

            for next in adj[cur]:
                ancestors[next].add(cur)
                ancestors[next].update(ancestors[cur])

                inDegree[next] -= 1
                if inDegree[next] == 0:
                    queue.append(next)

        return [u in ancestors[v] for u, v in queries]
        