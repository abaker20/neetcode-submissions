class Solution:
    def trap(self, height: List[int]) -> int:
        l = 0
        r = len(height) - 1
        depth = [0] * len(height)
        mx = 0
        while (l < r):
            mx = max(min(height[l],height[r]), mx)
            if height[l] > height[r]:
                depth[r] = mx
                r -= 1
            else:
                depth[l] = mx
                l += 1
        i = 0
        while i < len(depth):
            depth[i] = max(0, depth[i] - height[i])
            i += 1        

        return sum(depth)