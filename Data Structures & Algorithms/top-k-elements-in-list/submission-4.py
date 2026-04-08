class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        def nums2DictOfOccurrences(nums) -> dict:
            dictOfNumsToOccurrences = {}
            returnDict = {}
            for num in nums:
                if num in dictOfNumsToOccurrences:
                    dictOfNumsToOccurrences[num] += 1
                else:
                    dictOfNumsToOccurrences[num] = 1
            return dictOfNumsToOccurrences
        
        dictionaryOfOccurrences = nums2DictOfOccurrences(nums)
        sortedByOccurrences = sorted(dictionaryOfOccurrences.items(), 
                                    key=lambda item: item[1], reverse= True)
        returnedList = []
        for kFreq in range(k):
            returnedList.append(sortedByOccurrences[kFreq][0])
        return returnedList
        
