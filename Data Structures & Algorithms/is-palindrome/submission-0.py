class Solution:
    def isPalindrome(self, s: str) -> bool:
        st = ""
        for c in s:
            if c.isalnum():
                st += c.lower()

        l, r = 0, len(st) - 1
        while l < r:
            if st[r] != st[l]:
                return False
            l += 1
            r -= 1

        return True