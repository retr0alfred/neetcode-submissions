class Solution:
    def rob(self, nums: List[int]) -> int:
        dp = [-1] * (len(nums))
        def dfs(i, dp):
            print(dp)
            if i >= len(nums):
                return 0
            if dp[i] != -1:
                return dp[i]
            dp[i] = max(dfs(i+1, dp), nums[i] + dfs(i+2, dp))
            return max(dfs(i+1, dp), nums[i] + dfs(i+2, dp))
        print(dp)
        return dfs(0, dp)