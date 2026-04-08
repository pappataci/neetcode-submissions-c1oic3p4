class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        uniqueNumbers = set(nums)
        bestLength = 0 

        def startSequenceFrom(head, uniqueNums):
            currentLength = 1
            
            nextNum = head + 1 
            
            while nextNum in uniqueNums:
                currentLength += 1
                nextNum += 1
            return currentLength
            

        

        for num in uniqueNumbers:
            if num - 1 not in uniqueNumbers:
                sequenceCount = startSequenceFrom(num, uniqueNumbers)
                if sequenceCount > bestLength:
                    bestLength = sequenceCount
        return bestLength
