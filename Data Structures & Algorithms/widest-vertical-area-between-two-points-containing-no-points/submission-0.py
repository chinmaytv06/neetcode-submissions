class Solution:
    def maxWidthOfVerticalArea(self, points: List[List[int]]) -> int:
        x = []

        for p in points:
            x.append(p[0])

        x.sort()

        max_width = 0

        for i in range(1, len(x)):
            max_width = max(max_width, x[i] - x[i-1])

        return max_width