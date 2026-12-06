class Solution:
    def sortColors(self, a: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        for i in range(len(a)):
            for j in range(i+1,len(a)):
                if a[i] > a[j]:
                    a[i],a[j] = a[j],a[i]
        return a