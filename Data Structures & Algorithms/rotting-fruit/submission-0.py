class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        m, n = len(grid), len(grid[0])
        cnt = [[0] * n for _ in range(m)]
        q = deque()

        for i in range(m):
            for j in range(n):
                if grid[i][j] == 2:
                    q.append((i, j))
                    cnt[i][j] = 0

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while q:
            i, j = q.popleft()

            for di, dj in directions:
                ni, nj = i + di, j + dj

                if (0 <= ni < m and 0 <= nj < n and grid[ni][nj] == 1):
                    grid[ni][nj] = 2
                    cnt[ni][nj] = cnt[i][j] + 1
                    q.append((ni, nj))

        ans = 0

        for i in range(m):
            for j in range(n):
                if cnt[i][j] > ans:
                    ans = cnt[i][j]
                if grid[i][j] == 1 and cnt[i][j] == 0:
                    return -1
        
        return ans
        