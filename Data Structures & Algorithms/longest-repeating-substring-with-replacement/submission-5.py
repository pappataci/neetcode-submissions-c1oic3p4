class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        def isValidWindow(L,F,k):
            return L - F <= k
        maxLength = 0
        counts = {}
        left = 0 
        stringLength = len(s)
        F = 0
        for right in range(stringLength):
            currentChar = s[right]
            counts[currentChar] = counts.get(currentChar, 0) + 1
            F = max(F, counts[currentChar])
            if isValidWindow( right - left + 1, F, k):
                maxLength = max(maxLength, right - left + 1)
            else:
                counts[s[left]] -= 1
                left += 1
                
        return maxLength
