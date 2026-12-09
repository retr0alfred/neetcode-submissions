class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        def steal(arr):
            dp = [-1] * (len(nums) - 1)
            def dfs(i, arr):
                if i >= len(arr):
                    return 0
                if dp[i] != -1:
                    return dp[i]
                dp[i] = max(dfs(i+1, arr), dfs(i+2, arr) + arr[i])
                return dp[i]
            return (dfs(0, arr))
        return max(steal(nums[1:]), steal(nums[:-1]))