class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        orderedList = sorted(nums)
        returnedList = []

        lenList = len(orderedList)
        print(orderedList)
        for i in range(lenList):
            # print(f'i {i}')
            if i > lenList - 3 : 
                break

            if i > 0 and orderedList[i] == orderedList[i-1]:
                continue
            
            left = i + 1 
            right = lenList - 1 

            target = -orderedList[i]
            # print(target)
        
            while left < right:
                
                cSum = orderedList[left] + orderedList[right]
                # print(cSum)
                if cSum > target:
                    right -= 1
                elif cSum < target:
                    left +=1
                else:
                    returnedList.append([orderedList[i], orderedList[left], orderedList[right]])

                    left += 1
                    right -= 1

                    # skipping duplicates
                    while left < right and orderedList[left] == orderedList[left-1]:
                        left +=1

                    while left < right and orderedList[right] == orderedList[right+1]:
                        right -= 1
            
        return returnedList