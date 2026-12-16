class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        result = []
        n = numCourses
        adj = [[] for _ in range(n)]

        for a, b in prerequisites:
            adj[b].append(a)
        
        states = [0] * n

        def dfs(node):
            if states[node] == 1:
                return False
            elif states[node] == 2:
                return True
            else:
                states[node] = 1
                for nei in adj[node]:
                    if not dfs(nei):
                        return False
                states[node] = 2
                result.append(node)
                return True

        for i in range(n):
            if not dfs(i):
                return []

        result.reverse()
        return result