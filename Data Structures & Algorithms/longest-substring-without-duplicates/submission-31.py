class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        stringLength = len(s)

        if stringLength  <= 1: 
            return stringLength
        
        maxLength, currentLength = 0, 0 
        left, right = 0, 0
        
        leftChar   = s[left]
        currentSet = set()

        for right in range(len(s)):
            while s[right] in currentSet:
                currentSet.remove(s[left])
                left += 1
                
            currentSet.add(s[right])
            maxLength = max(maxLength, right-left+1)
    
        return maxLength 