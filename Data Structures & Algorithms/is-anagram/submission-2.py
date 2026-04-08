class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        def char_counts(s):
            occurrences  = {}
            for letter in s:
                if letter in occurrences:
                    occurrences[letter] += 1
                else:
                    occurrences[letter] = 1 
            return occurrences

        if len(s) != len(t):
            return False
        
        sDictOfOccurrences = char_counts(s)
        tDictOfOCcurrences = char_counts(t)
        return sDictOfOccurrences == tDictOfOCcurrences
