class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        ans = 0
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        def dfs(i, j):
            stack = [(i, j)]
            grid[i][j] = 0
            area = 0

            while stack:
                x, y = stack.pop()
                area += 1

                for dx, dy in directions:
                    nx, ny = x + dx, y + dy

                    if (0 <= nx < m and
                        0 <= ny < n and
                        grid[nx][ny] == 1):

                        grid[nx][ny] = 0
                        stack.append((nx, ny))

            return area

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1:
                    ans = max(ans, dfs(i, j))
        
        return ans

