class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hashTable = dict()
        for value in nums:
            if value in hashTable.keys():
                return True
            else:
                hashTable[value] = True
        return False
