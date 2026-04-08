class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        def progressiveProductButSelf(nums):
            productsList = [1] # neutral element for multiplication
            for i in range(1,len(nums)):
                previousProduct = productsList[i-1]
                productsList.append( previousProduct * nums[i-1] )
            return productsList

        if len(nums) <= 1 : 
            return nums
        

        leftList = progressiveProductButSelf(nums)
        reverseList = list(reversed(nums))

        rightList = progressiveProductButSelf(reverseList)
        rightList.reverse()
        returnedList = [] 
        
        for item in zip(leftList, rightList):
            returnedList.append(item[0]*item[1])


        
        return returnedList