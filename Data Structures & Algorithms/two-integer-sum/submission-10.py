class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        missingValues = {}
        for i, num in enumerate(nums):
            reminder = target - num
            if num in missingValues:
                print(missingValues[num], i)
                return [missingValues[num], i]
            else:
                missingValues[reminder] = i