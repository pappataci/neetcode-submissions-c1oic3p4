class Solution:
    def trap(self, height: List[int]) -> int:
        left, right = 0, len(height) - 1
        highestLeft, highestRight = 0, 0
        totalWater = 0 
        while left < right:
            if height[left] > height[right]:
                if height[right] > highestRight:
                    highestRight = height[right]
                else:
                    totalWater += highestRight - height[right]
                right -= 1 
            else:

                if height[left] > highestLeft:
                    highestLeft = height[left]
                else:
                    totalWater += highestLeft - height[left]
                left += 1


                
        return totalWater