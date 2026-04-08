class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        missingValues = {}
        for i, num in enumerate(nums):
            remainder = target - num
            if num in missingValues:
                 
                return [missingValues[num], i]
            else:
                missingValues[remainder] = i