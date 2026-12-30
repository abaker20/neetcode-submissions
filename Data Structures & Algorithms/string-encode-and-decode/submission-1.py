class Solution:

    def encode(self, strs: List[str]) -> str:
        output = ""
        for word in strs:
            output += str(len(word)) + "#" + word
        return output


    def decode(self, s: str) -> List[str]:
        i = 0
        counter = 0
        output = []
        while i < len(s):
            if (s[i] == '#'):
                output.append(s[i+1:i+1+counter])
                i += counter
                counter = 0
            else:
                counter *= 10
                counter += int(s[i])
            i += 1
        return output