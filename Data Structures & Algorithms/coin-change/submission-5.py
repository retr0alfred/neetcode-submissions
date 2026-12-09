class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        n = len(coins)
        dp = [[-1] * (amount + 1) for _ in range(n)]
        print(dp)
        def dfs(i, cur):
            if cur == amount:
                return 0
            if cur > amount or i == len(coins):
                return float('inf')
            if dp[i][cur] != -1:
                return dp[i][cur]
            take = 1 + dfs(i, cur + coins[i])
            skip = dfs(i+1, cur)
            dp[i][cur] = min(take, skip)
            return dp[i][cur]

        ans = dfs(0,0)
        if ans == float('inf'):
            return -1
        else:
            return ans