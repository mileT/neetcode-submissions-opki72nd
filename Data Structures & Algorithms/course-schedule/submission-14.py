class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        n = numCourses
        adj = [[] for _ in range(n)]

        for a, b in prerequisites:
            adj[b].append(a)

        states = [0] * n # 0: not visited, 1: visiting, 2: visited 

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
                return True
        
        for i in range(n):
            if not dfs(i) or states[i] != 2:
                return False
        return True
                
        


        
        