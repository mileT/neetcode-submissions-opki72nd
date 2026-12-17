class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        n = len(grid[0])
        dp = [float("inf")] * n
        dp[0] = 0

        for row in grid:
            for j in range(n):
                # dp[j] still holds the value from the row above;
                # dp[j-1] was already updated to this row
                dp[j] = min(dp[j], dp[j - 1] if j > 0 else float("inf")) + row[j]

        return dp[n - 1]
        