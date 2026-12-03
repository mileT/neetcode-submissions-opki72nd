class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        grid = obstacleGrid
        m, n = len(grid), len(grid[0])
        dp = {(0, 0): 1}

        def dfs(r, c):
            if r < 0 or c < 0 or grid[r][c] == 1:
                return 0
            if (r, c) in dp:
                return dp[(r, c)]
            else:
                dp[(r, c)] = dfs(r - 1,c) + dfs(r, c - 1)
            return dp[(r, c)]

        return dfs(m - 1, n - 1)
        
        