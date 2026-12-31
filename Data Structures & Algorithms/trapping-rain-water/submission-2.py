class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        depth = [0] * len(height)
        total = 0
        mx = 0
        while (l < r):
            mx = max(min(height[l],height[r]), mx)
            if height[l] > height[r]:
                depth[r] = mx
                total += max(0, mx - height[r])
                r -= 1
            else:
                depth[l] = mx
                total += max(0, mx - height[l])
                l += 1
        return total