class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        total = 0
        mx = 0
        while (l < r):
            mx = max(min(height[l],height[r]), mx)
            if height[l] > height[r]:
                total += max(0, mx - height[r])
                r -= 1
            else:
                total += max(0, mx - height[l])
                l += 1
        return total