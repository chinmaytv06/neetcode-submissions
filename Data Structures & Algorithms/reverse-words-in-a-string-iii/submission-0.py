class Solution:
    def reverseWords(self, s: str) -> str:
        if len(s) == 1:
            return s

        x = s.split()

        result = ""
        for i in range(len(x)):
            result += x[i][::-1]
            result += " "
        return result.strip()