class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[-1] * n for _ in range(m)] 
        def step(i, j):
            if i < 0 or i >= m or j < 0 or j >= n:
                return 0
            if i == m-1 and j == n-1:
                return 1
            if dp[i][j] != -1:
                return dp[i][j]
            dp[i][j] = step(i+1, j) + step(i, j+1)
            return dp[i][j]
        return step(0,0)