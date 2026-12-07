class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        n = numCourses
        adj = {i: [] for i in range(n)}
        for course, pre in prerequisites:
            adj[course].append(pre)

        visiting = set()

        def dfs(node):
            if node in visiting:
                return False
            if adj[node] == []:
                return True
            
            visiting.add(node)
            for pre in adj[node]:
                if not dfs(pre):
                    return False
            visiting.remove(node)
            adj[node] = []
            return True

        for c in range(n):
            if not dfs(c):
                return False
        return True