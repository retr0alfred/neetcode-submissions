class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(index, curlst, total):
            if total == target:
                res.append(curlst.copy())
                return 
            if index >= len(nums) or total > target:
                return
            curlst.append(nums[index])
            dfs(index, curlst, total + nums[index])
            curlst.pop()
            dfs(index + 1, curlst, total)
        dfs(0, [], 0)
        return res