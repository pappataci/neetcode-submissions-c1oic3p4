class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        bestArea = 0

        left, right = 0, len(heights) - 1

        while left < right:
            leftV , rightV = heights[left], heights[right]
            h = min(leftV, rightV)
            currentArea = (right - left ) * h 
            
            if currentArea > bestArea:
                bestArea = currentArea

            if heights[left] <  heights[right]:
                left += 1
            else: 
                right -=1

        return bestArea