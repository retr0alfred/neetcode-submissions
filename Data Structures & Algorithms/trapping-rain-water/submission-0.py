class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        lmax, rmax = height[left], height[right]
        total = 0
        while left < right:
            if lmax < rmax:
                left += 1
                lmax = max(lmax, height[left])
                total += lmax - height[left]
            else:
                right -= 1
                rmax = max(rmax, height[right])
                total += rmax - height[right]
        return total
            