class Solution:
    
    subBoardDim = 3
    boardDim = 9 

    def isValidSudoku(self, board: List[List[str]]) -> bool:    
        def initDictOccurrences() -> dict:
            returnDict = {}
            for iKey in range(self.boardDim):
                returnDict[iKey] = 9*[0]
            return returnDict

        def getValue(boardElement:str) -> int:
            if boardElement == '.':
                return 0
            return int(boardElement)

        def getValidator(mappingFcn):
            internalDict = initDictOccurrences()
            def validateInput(boardI, boardJ, value):
                
                if value == 0:
                    return True
                
                internalIndex = mappingFcn(boardI, boardJ)
                
                currFreqList = internalDict[internalIndex]
                if currFreqList[value-1] == 1:
                    return False
                else:
                    currFreqList[value-1] = 1
                    internalDict[internalIndex] = currFreqList
                    return True

            return validateInput

        rowMapping = lambda i, j: i
        colMapping = lambda i, j: j
        subboardMappping = lambda i,j : 3*(i//3) + j//3

        rowValidator = getValidator(rowMapping)
        colValidator = getValidator(colMapping)
        subboardValidator = getValidator(subboardMappping)

        for iRow in range(self.boardDim):
            for jCol in range(self.boardDim):
                value = getValue(board[iRow][jCol])
                
                if not rowValidator(iRow, jCol, value):
                    return False

                if not colValidator(iRow, jCol, value):
                    return False
                
                if not subboardValidator(iRow, jCol, value):
                    return False
        return True
