class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: List[List[int]]) -> int:
        m, n = len(obstacleGrid), len(obstacleGrid[0])
        dp = [0] * (n + 1)
        if obstacleGrid[0][0] == 1 or obstacleGrid[m - 1][n - 1] == 1:
            return 0
        dp[1] = 1

        for i in range(1,(m + 1)):
            for j in range(1, (n + 1)):
                if obstacleGrid[i - 1][j - 1] == 1:
                    dp[j] = 0
                else:
                    dp[j] += dp[j - 1] 

        return dp[n]


        