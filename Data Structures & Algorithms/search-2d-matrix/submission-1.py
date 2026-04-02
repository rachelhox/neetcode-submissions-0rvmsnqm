class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix:
            return False

        ROWS, COLS = len(matrix) - 1, len(matrix[0]) - 1    

        startR, startC = 0, 0
        endR, endC = ROWS, COLS

        while startR <= endR and startC <= endC:
            midR, midC = (startR + endR) // 2, (startC + endC) // 2

            if matrix[midR][midC] > target:
                endC -= 1
                if endC < 0:
                    endR -= 1
                    if endR < 0:
                        break
                    endC = COLS
            elif matrix[midR][midC] < target:
                startC += 1
                if startC > COLS:
                    startR += 1
                    if startR > ROWS:
                        break
                    startC = 0
            else:
                return True
        return False


        