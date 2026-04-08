class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        leftPos, rightPos = 0, len(numbers) - 1
        while leftPos < rightPos:
            leftValue , rightValue = numbers[leftPos], numbers[rightPos]
            currentSum = leftValue + rightValue
            if currentSum < target:
                leftPos += 1
            if currentSum > target:
                rightPos -= 1
            if currentSum == target:
                break
        return [leftPos+1, rightPos+1]