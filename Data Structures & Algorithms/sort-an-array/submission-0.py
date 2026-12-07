class Solution:
    def sortArray(self, numbers: List[int]) -> List[int]:
        size = len(numbers)
        for i in range(1,size):
            temp = numbers[i]
            for j in range(i-1,-1,-1):
                if (numbers[j] > temp):
                #shift
                    numbers[j+1] = numbers[j]
                    numbers[j] = temp
                else:
                    break
        return numbers
        