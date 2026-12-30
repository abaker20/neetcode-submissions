class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set()

        if len(nums) == 0:
            return 0
        most = 1

        for n in nums:
            s.add(n)
        for n in s:
            count = 1
            x = n + 1
            if n - 1 not in s:
                while x in s:
                    count +=1
                    most = max(count, most) 
                    x+= 1
        return most
