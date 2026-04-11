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

        def updateOccurrences(initDict, toBeDeleted, toBeAdded):
            if initDict[toBeDeleted] == 1:
                del initDict[toBeDeleted]
            else:
                initDict[toBeDeleted] -= 1
            
            if toBeAdded in initDict:
                initDict[toBeAdded] += 1
            else:
                initDict[toBeAdded] = 1
            return initDict
        
        if lenS2 < lenPrototype:
            return False

        prototypeOccurrunces = stringToOccurrences(s1)
        
        targetOccurrences = stringToOccurrences(s2[0:lenPrototype])

        if targetOccurrences == prototypeOccurrunces:
            return True

        print(targetOccurrences)
        
        for initPointer in range(1, lenS2 - lenPrototype + 1):
            endPoint = initPointer + lenPrototype - 1
            print(initPointer, s2[initPointer-1], s2[endPoint])
            targetOccurrences = updateOccurrences(targetOccurrences, 
                                    s2[initPointer-1], 
                                    s2[endPoint])

            if targetOccurrences == prototypeOccurrunces:
                return True
        return False
             
        # # scanning is on target
        # for initPointer in range(lenS2 - lenPrototype + 1):
        #     endPoint = initPointer + lenPrototype 
        #     currentTarget = s2[initPointer : endPoint]

        #     if prototypeOccurrunces == stringToOccurrences(currentTarget):
        #         return True

        return False