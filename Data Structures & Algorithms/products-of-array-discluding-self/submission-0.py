class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)   
        left = [1] * n
        right = [1] * n
        x = 1
        y = 1
        for i in range (n):
            if (i != 0):
                x *= nums[i - 1]
                left[i] = x
        
        for i in range (n - 1, -1, -1):
            if (i != n - 1):
                y *= nums[i + 1]
                right[i] = y
    
        return [left[i] * right[i] for i in range(n)]
                