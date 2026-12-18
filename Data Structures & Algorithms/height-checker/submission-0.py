class Solution:
    def heightChecker(self, h: List[int]) -> int:
        exp = sorted(h)
        count = 0
        for i in range(len(h)):
            if h[i] != exp[i]:
                count+=1
        return count