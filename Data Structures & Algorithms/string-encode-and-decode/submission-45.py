class Solution:
    
    finalChar = "!"
    separator = "_"

    def encode(self, strs: List[str]) -> str:
        
        header = ""
        content = ""


        for string in strs:
            stringLen = len(string)
            header += str(stringLen) + self.separator
            content += string
        
        header = header[:-1] + self.finalChar
         
        return header+content

    def decode(self, s: str) -> List[str]:
        def splitHeaderFromContent(s):
            for pos in range(len(s)):
                if s[pos] == self.finalChar:
                    return s[:pos], s[pos+1:]
        
        def headerToLengths(header):
            
            listOfLengths = header.split(self.separator)
            return [int(x) for x in listOfLengths]


        header, payload = splitHeaderFromContent(s)
        
        if header is "":
            return []


        listOfLengths = headerToLengths(header)
        
        startWord = 0
        returnList = []
         
        
        for currentLength in listOfLengths:
            nextItem = payload[startWord:startWord+currentLength]
             
            returnList.append(nextItem)
            startWord += currentLength
        
        return returnList
        
        
