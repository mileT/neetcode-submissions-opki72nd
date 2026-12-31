class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        m, n = len(heights), len(heights[0])
        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        minHeap = [(0, 0, 0)] # (effort, r, c)
        efforts = [[float('inf')] * n for _ in range(m)]
        efforts[0][0] = 0

        while minHeap:
            effort, row, col = heapq.heappop(minHeap)
            if row == m - 1 and col == n - 1:
                return effort
            for dx, dy in directions:
                r, c = row + dx, col + dy
                if 0 <= r < m and 0 <= c < n:
                    newEffort = max(effort, abs(heights[r][c] - heights[row][col]))
                    if newEffort < efforts[r][c]:
                        efforts[r][c] = newEffort
                        heapq.heappush(minHeap, (newEffort, r, c))

        return -1
        