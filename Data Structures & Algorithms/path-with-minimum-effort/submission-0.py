class Solution:
    def minimumEffortPath(self, heights: List[List[int]]) -> int:
        m, n = len(heights), len(heights[0])
        visit = set()
        minHeap = [[0, 0, 0]] # [diff, row, col]
        directions = [[0, 1], [0, -1], [1, 0], [-1, 0]]

        while minHeap:
            diff, row, col = heapq.heappop(minHeap)
            if (row, col) in visit:
                continue
            visit.add((row, col))
            if (row, col) == (m - 1, n - 1):
                return diff

            for dr, dc in directions:
                r, c = row + dr, col + dc
                if (r < 0 or c < 0 or r >= m or c >= n or (r, c) in visit):
                    continue
                newDiff = max(diff, abs(heights[row][col] - heights[r][c]))
                heapq.heappush(minHeap, [newDiff, r, c])        

        return 0