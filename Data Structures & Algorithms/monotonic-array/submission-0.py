class Solution:
    def isMonotonic(self, nums: List[int]) -> bool:
        inc = desc = True
        for i in range(len(nums)):
            for j in range(i+1,len(nums)):
                if nums[i] < nums[j]:
                    desc = False
                if nums[i] > nums[j]:
                    inc = False
                
        return inc or desc
