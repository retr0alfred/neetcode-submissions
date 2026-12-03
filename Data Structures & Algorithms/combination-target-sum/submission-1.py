class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        def dfs(index, lst, total):
            if total == target:
                res.append(lst.copy())
                return
            if index >= len(nums) or total > target:
                return
            lst.append(nums[index])
            dfs(index, lst, total + nums[index])
            lst.pop()
            dfs(index + 1, lst, total)
        dfs(0, [], 0)
        return res