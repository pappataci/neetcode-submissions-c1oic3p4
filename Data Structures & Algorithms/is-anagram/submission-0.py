class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        def getOccurrencesOfString(s):
            occurrences  = {}
            for letter in s:
                if letter in occurrences:
                    occurrences[letter] += 1
                else:
                    occurrences[letter] = 1 
            return occurrences

        if len(s) != len(t):
            return False
        else:
            sDictOfOccurrences = getOccurrencesOfString(s)
            tDictOfOCcurrences = getOccurrencesOfString(t)
        return sDictOfOccurrences == tDictOfOCcurrences
