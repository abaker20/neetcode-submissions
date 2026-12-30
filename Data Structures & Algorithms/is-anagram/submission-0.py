class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(t) != len(s):
            return False
        hashmap = {}
        for letter in s:
            hashmap[letter] = hashmap.get(letter, 0) + 1
        for letter in t:
            if letter not in hashmap:
                return False
            else:
                hashmap[letter] -= 1
        for k, v in hashmap.items():
            if v != 0:
                return False
        return True