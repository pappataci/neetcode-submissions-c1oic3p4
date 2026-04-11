class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # s1 prototype
        lenPrototype , lenS2 = len(s1), len(s2)

        def stringToOccurrences(s:str) -> dict:
            returnDict = {}
            for c in s:
                if c in returnDict:
                    returnDict[c] += 1
                else:
                    returnDict[c] = 1
            return returnDict
        
        if lenS2 < lenPrototype:
            return False

        prototypeOccurrunces = stringToOccurrences(s1)
         
        # scanning is on target
        for initPointer in range(lenS2 - lenPrototype + 1):
            endPoint = initPointer + lenPrototype 
            currentTarget = s2[initPointer : endPoint]
            print(currentTarget)
            if prototypeOccurrunces == stringToOccurrences(currentTarget):
                return True

        return False